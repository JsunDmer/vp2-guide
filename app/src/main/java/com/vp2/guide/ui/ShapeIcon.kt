package com.vp2.guide.ui

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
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

/** 装备形状的中文名。键与 tools/item_shape.py 的 SHAPE_LABELS 保持一致。 */
fun shapeLabel(shape: String): String = when (shape) {
    "ring" -> "戒指"
    "bracelet" -> "手镯"
    "amulet" -> "护符吊坠"
    "earring" -> "耳环"
    "glasses" -> "眼镜"
    "crown" -> "头冠发饰"
    "cloak" -> "斗篷衣物"
    "glove" -> "手套手甲"
    "book" -> "书卷卡片"
    "coin" -> "钱币"
    "emblem" -> "纹章刻印"
    "doll" -> "人偶"
    "eye" -> "眼睛"
    "bottle" -> "药瓶罐"
    "plant" -> "花草种子"
    "feather" -> "羽毛翼"
    "orb" -> "宝珠矿石"
    "scale" -> "鳞甲皮革"
    "fang" -> "牙角爪"
    "blade" -> "武器形"
    "bone" -> "骨骼"
    "heart" -> "心脏"
    "flame" -> "炎雷能量"
    "creature" -> "生物"
    "box" -> "箱匣"
    "misc" -> "杂物"
    "sword" -> "剑"
    "great" -> "大剑"
    "bow" -> "弓"
    "staff" -> "杖"
    "spear" -> "枪"
    "knuckle" -> "拳套"
    "ether" -> "透器"
    "head" -> "头盔"
    "body" -> "铠甲"
    "arm" -> "护腕"
    "leg" -> "靴子"
    else -> "杂物"
}

/** 饰品按形态筛选时的展示顺序（与 tools/item_shape.py 的 ACC_RULES 对应） */
val ACCESSORY_SHAPE_ORDER = listOf(
    "ring", "bracelet", "amulet", "earring", "glasses", "crown", "cloak", "glove",
    "book", "coin", "emblem", "doll", "eye", "bottle", "plant", "feather",
    "orb", "scale", "fang", "blade", "bone", "heart", "flame", "creature", "box", "misc"
)

/**
 * 装备形状矢量图标：不依赖图片资源，按形状用几何图形画出轮廓，
 * 让饰品不再只是一个名词（例如「鳞」「护符」「宝珠」各有对应的轮廓）。
 */
@Composable
fun ShapeIcon(shape: String, tint: Color, size: Dp = 40.dp, modifier: Modifier = Modifier) {
    Canvas(modifier = modifier.size(size)) {
        drawShape(shape, tint)
    }
}

private fun DrawScope.drawShape(shape: String, tint: Color) {
    val s = size.minDimension
    val fill = tint.copy(alpha = 0.22f)
    val sw = s * 0.075f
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

    when (shape) {
        "ring" -> {
            drawCircle(tint, radius = s * 0.28f, center = o(0.5f, 0.58f), style = stroke)
            val gem = path {
                moveTo(0.5f * s, 0.10f * s); lineTo(0.62f * s, 0.24f * s)
                lineTo(0.5f * s, 0.38f * s); lineTo(0.38f * s, 0.24f * s); close()
            }
            fillStroke(gem)
        }
        "bracelet" -> {
            drawArc(tint, 200f, 140f, false, topLeft = o(0.16f, 0.22f), size = sz(0.68f, 0.68f), style = stroke)
            drawCircle(tint, radius = s * 0.06f, center = o(0.5f, 0.20f))
            drawCircle(tint, radius = s * 0.06f, center = o(0.24f, 0.30f))
            drawCircle(tint, radius = s * 0.06f, center = o(0.76f, 0.30f))
        }
        "amulet" -> {
            line(0.18f, 0.12f, 0.5f, 0.42f)
            line(0.82f, 0.12f, 0.5f, 0.42f)
            val p = path {
                moveTo(0.5f * s, 0.44f * s); lineTo(0.68f * s, 0.64f * s)
                lineTo(0.5f * s, 0.90f * s); lineTo(0.32f * s, 0.64f * s); close()
            }
            fillStroke(p)
        }
        "earring" -> {
            drawArc(tint, 200f, 160f, false, topLeft = o(0.28f, 0.12f), size = sz(0.44f, 0.44f), style = stroke)
            drawCircle(fill, radius = s * 0.14f, center = o(0.5f, 0.72f))
            drawCircle(tint, radius = s * 0.14f, center = o(0.5f, 0.72f), style = stroke)
        }
        "glasses" -> {
            drawCircle(tint, radius = s * 0.20f, center = o(0.28f, 0.55f), style = stroke)
            drawCircle(tint, radius = s * 0.20f, center = o(0.72f, 0.55f), style = stroke)
            line(0.47f, 0.53f, 0.53f, 0.53f)
            line(0.09f, 0.48f, 0.02f, 0.38f)
            line(0.91f, 0.48f, 0.98f, 0.38f)
        }
        "crown" -> {
            val p = path {
                moveTo(0.14f * s, 0.74f * s); lineTo(0.10f * s, 0.32f * s)
                lineTo(0.32f * s, 0.50f * s); lineTo(0.5f * s, 0.22f * s)
                lineTo(0.68f * s, 0.50f * s); lineTo(0.90f * s, 0.32f * s)
                lineTo(0.86f * s, 0.74f * s); close()
            }
            fillStroke(p)
            line(0.16f, 0.82f, 0.84f, 0.82f)
        }
        "cloak" -> {
            val p = path {
                moveTo(0.36f * s, 0.14f * s); lineTo(0.64f * s, 0.14f * s)
                lineTo(0.80f * s, 0.42f * s); lineTo(0.88f * s, 0.88f * s)
                lineTo(0.12f * s, 0.88f * s); lineTo(0.20f * s, 0.42f * s); close()
            }
            fillStroke(p)
            line(0.5f, 0.14f, 0.5f, 0.88f)
        }
        "glove" -> {
            val p = path {
                moveTo(0.30f * s, 0.88f * s); lineTo(0.30f * s, 0.46f * s)
                lineTo(0.24f * s, 0.32f * s); lineTo(0.36f * s, 0.28f * s)
                lineTo(0.42f * s, 0.42f * s); lineTo(0.42f * s, 0.16f * s)
                lineTo(0.54f * s, 0.16f * s); lineTo(0.54f * s, 0.40f * s)
                lineTo(0.62f * s, 0.18f * s); lineTo(0.73f * s, 0.22f * s)
                lineTo(0.66f * s, 0.48f * s); lineTo(0.78f * s, 0.36f * s)
                lineTo(0.86f * s, 0.44f * s); lineTo(0.68f * s, 0.88f * s); close()
            }
            fillStroke(p)
        }
        "book" -> {
            drawRoundRect(fill, o(0.20f, 0.16f), sz(0.60f, 0.68f), CornerRadius(s * 0.05f))
            drawRoundRect(tint, o(0.20f, 0.16f), sz(0.60f, 0.68f), CornerRadius(s * 0.05f), style = stroke)
            line(0.34f, 0.16f, 0.34f, 0.84f, w = sw * 0.7f)
            line(0.44f, 0.36f, 0.68f, 0.36f, w = sw * 0.6f)
            line(0.44f, 0.50f, 0.68f, 0.50f, w = sw * 0.6f)
        }
        "coin" -> {
            drawCircle(fill, radius = s * 0.34f, center = o(0.5f, 0.5f))
            drawCircle(tint, radius = s * 0.34f, center = o(0.5f, 0.5f), style = stroke)
            drawCircle(tint, radius = s * 0.20f, center = o(0.5f, 0.5f), style = Stroke(width = sw * 0.7f))
            line(0.5f, 0.38f, 0.5f, 0.62f, w = sw * 0.6f)
        }
        "emblem" -> {
            val p = path {
                moveTo(0.5f * s, 0.10f * s); lineTo(0.82f * s, 0.24f * s)
                lineTo(0.78f * s, 0.62f * s); lineTo(0.5f * s, 0.90f * s)
                lineTo(0.22f * s, 0.62f * s); lineTo(0.18f * s, 0.24f * s); close()
            }
            fillStroke(p)
            line(0.5f, 0.30f, 0.5f, 0.68f, w = sw * 0.7f)
            line(0.34f, 0.46f, 0.66f, 0.46f, w = sw * 0.7f)
        }
        "doll" -> {
            drawCircle(fill, radius = s * 0.15f, center = o(0.5f, 0.26f))
            drawCircle(tint, radius = s * 0.15f, center = o(0.5f, 0.26f), style = stroke)
            val body = path {
                moveTo(0.34f * s, 0.86f * s); lineTo(0.40f * s, 0.44f * s)
                lineTo(0.60f * s, 0.44f * s); lineTo(0.66f * s, 0.86f * s); close()
            }
            fillStroke(body)
        }
        "eye" -> {
            val p = path {
                moveTo(0.08f * s, 0.5f * s); quadraticBezierTo(0.5f * s, 0.12f * s, 0.92f * s, 0.5f * s)
                quadraticBezierTo(0.5f * s, 0.88f * s, 0.08f * s, 0.5f * s); close()
            }
            fillStroke(p)
            drawCircle(tint, radius = s * 0.14f, center = o(0.5f, 0.5f))
            drawCircle(Color(0xFF0D1220), radius = s * 0.06f, center = o(0.5f, 0.5f))
        }
        "bottle" -> {
            drawRoundRect(fill, o(0.34f, 0.14f), sz(0.32f, 0.20f), CornerRadius(s * 0.03f))
            drawRoundRect(tint, o(0.34f, 0.14f), sz(0.32f, 0.20f), CornerRadius(s * 0.03f), style = stroke)
            val p = path {
                moveTo(0.26f * s, 0.40f * s); lineTo(0.74f * s, 0.40f * s)
                lineTo(0.82f * s, 0.86f * s); lineTo(0.18f * s, 0.86f * s); close()
            }
            fillStroke(p)
            line(0.26f, 0.58f, 0.74f, 0.58f, w = sw * 0.6f)
        }
        "plant" -> {
            line(0.5f, 0.88f, 0.5f, 0.36f)
            drawOval(fill, o(0.14f, 0.42f), sz(0.32f, 0.22f))
            drawOval(tint, o(0.14f, 0.42f), sz(0.32f, 0.22f), style = stroke)
            drawOval(fill, o(0.54f, 0.42f), sz(0.32f, 0.22f))
            drawOval(tint, o(0.54f, 0.42f), sz(0.32f, 0.22f), style = stroke)
            drawCircle(fill, radius = s * 0.13f, center = o(0.5f, 0.24f))
            drawCircle(tint, radius = s * 0.13f, center = o(0.5f, 0.24f), style = stroke)
        }
        "feather" -> {
            val p = path {
                moveTo(0.74f * s, 0.14f * s); quadraticBezierTo(0.24f * s, 0.30f * s, 0.22f * s, 0.76f * s)
                quadraticBezierTo(0.64f * s, 0.72f * s, 0.74f * s, 0.14f * s); close()
            }
            fillStroke(p)
            line(0.26f, 0.82f, 0.66f, 0.28f, w = sw * 0.6f)
        }
        "orb" -> {
            val p = path {
                moveTo(0.5f * s, 0.10f * s); lineTo(0.84f * s, 0.38f * s)
                lineTo(0.72f * s, 0.84f * s); lineTo(0.28f * s, 0.84f * s)
                lineTo(0.16f * s, 0.38f * s); close()
            }
            fillStroke(p)
            line(0.16f, 0.38f, 0.84f, 0.38f, w = sw * 0.6f)
            line(0.5f, 0.10f, 0.38f, 0.38f)
            line(0.5f, 0.10f, 0.62f, 0.38f)
            line(0.38f, 0.38f, 0.5f, 0.84f, w = sw * 0.6f)
            line(0.62f, 0.38f, 0.5f, 0.84f, w = sw * 0.6f)
        }
        "scale" -> {
            val p = path {
                moveTo(0.22f * s, 0.26f * s); lineTo(0.78f * s, 0.26f * s)
                lineTo(0.88f * s, 0.80f * s); lineTo(0.12f * s, 0.80f * s); close()
            }
            fillStroke(p)
            line(0.30f, 0.42f, 0.42f, 0.66f, w = sw * 0.6f)
            line(0.50f, 0.42f, 0.58f, 0.66f, w = sw * 0.6f)
            line(0.70f, 0.42f, 0.74f, 0.66f, w = sw * 0.6f)
        }
        "fang" -> {
            val p = path {
                moveTo(0.28f * s, 0.16f * s); quadraticBezierTo(0.76f * s, 0.26f * s, 0.78f * s, 0.80f * s)
                quadraticBezierTo(0.42f * s, 0.72f * s, 0.28f * s, 0.16f * s); close()
            }
            fillStroke(p)
            line(0.34f, 0.30f, 0.58f, 0.56f, w = sw * 0.5f)
        }
        "blade" -> {
            line(0.5f, 0.08f, 0.5f, 0.66f, w = sw * 1.4f)
            val tip = path {
                moveTo(0.5f * s, 0.06f * s); lineTo(0.58f * s, 0.22f * s)
                lineTo(0.42f * s, 0.22f * s); close()
            }
            fillStroke(tip)
            line(0.28f, 0.66f, 0.72f, 0.66f)
            line(0.5f, 0.66f, 0.5f, 0.90f)
            drawCircle(tint, radius = s * 0.06f, center = o(0.5f, 0.90f))
        }
        "bone" -> {
            line(0.30f, 0.30f, 0.70f, 0.70f, w = sw * 1.5f)
            drawCircle(fill, radius = s * 0.13f, center = o(0.24f, 0.24f))
            drawCircle(tint, radius = s * 0.13f, center = o(0.24f, 0.24f), style = stroke)
            drawCircle(fill, radius = s * 0.13f, center = o(0.76f, 0.76f))
            drawCircle(tint, radius = s * 0.13f, center = o(0.76f, 0.76f), style = stroke)
            drawCircle(fill, radius = s * 0.11f, center = o(0.36f, 0.18f))
            drawCircle(tint, radius = s * 0.11f, center = o(0.36f, 0.18f), style = stroke)
            drawCircle(fill, radius = s * 0.11f, center = o(0.82f, 0.64f))
            drawCircle(tint, radius = s * 0.11f, center = o(0.82f, 0.64f), style = stroke)
        }
        "heart" -> {
            val p = path {
                moveTo(0.5f * s, 0.86f * s)
                cubicTo(0.08f * s, 0.58f * s, 0.10f * s, 0.18f * s, 0.32f * s, 0.18f * s)
                cubicTo(0.42f * s, 0.18f * s, 0.48f * s, 0.28f * s, 0.5f * s, 0.34f * s)
                cubicTo(0.52f * s, 0.28f * s, 0.58f * s, 0.18f * s, 0.68f * s, 0.18f * s)
                cubicTo(0.90f * s, 0.18f * s, 0.92f * s, 0.58f * s, 0.5f * s, 0.86f * s)
                close()
            }
            fillStroke(p)
        }
        "flame" -> {
            val p = path {
                moveTo(0.52f * s, 0.08f * s)
                cubicTo(0.72f * s, 0.30f * s, 0.82f * s, 0.46f * s, 0.74f * s, 0.68f * s)
                cubicTo(0.68f * s, 0.86f * s, 0.54f * s, 0.92f * s, 0.46f * s, 0.90f * s)
                cubicTo(0.24f * s, 0.86f * s, 0.16f * s, 0.62f * s, 0.30f * s, 0.44f * s)
                cubicTo(0.36f * s, 0.36f * s, 0.40f * s, 0.32f * s, 0.42f * s, 0.22f * s)
                cubicTo(0.46f * s, 0.30f * s, 0.48f * s, 0.34f * s, 0.52f * s, 0.08f * s)
                close()
            }
            fillStroke(p)
        }
        "creature" -> {
            drawOval(fill, o(0.26f, 0.34f), sz(0.48f, 0.46f))
            drawOval(tint, o(0.26f, 0.34f), sz(0.48f, 0.46f), style = stroke)
            drawCircle(tint, radius = s * 0.11f, center = o(0.5f, 0.26f))
            line(0.42f, 0.18f, 0.30f, 0.10f, w = sw * 0.7f)
            line(0.58f, 0.18f, 0.70f, 0.10f, w = sw * 0.7f)
            line(0.36f, 0.76f, 0.28f, 0.90f, w = sw * 0.7f)
            line(0.64f, 0.76f, 0.72f, 0.90f, w = sw * 0.7f)
        }
        "box" -> {
            drawRoundRect(fill, o(0.16f, 0.34f), sz(0.68f, 0.46f), CornerRadius(s * 0.05f))
            drawRoundRect(tint, o(0.16f, 0.34f), sz(0.68f, 0.46f), CornerRadius(s * 0.05f), style = stroke)
            line(0.16f, 0.46f, 0.84f, 0.46f)
            line(0.5f, 0.34f, 0.5f, 0.54f)
            drawCircle(tint, radius = s * 0.045f, center = o(0.5f, 0.50f))
        }
        "sword" -> {
            line(0.5f, 0.06f, 0.5f, 0.68f, w = sw * 1.3f)
            line(0.24f, 0.66f, 0.76f, 0.66f)
            line(0.5f, 0.66f, 0.5f, 0.92f)
        }
        "great" -> {
            val p = path {
                moveTo(0.5f * s, 0.06f * s); lineTo(0.70f * s, 0.22f * s)
                lineTo(0.66f * s, 0.66f * s); lineTo(0.34f * s, 0.66f * s)
                lineTo(0.30f * s, 0.22f * s); close()
            }
            fillStroke(p)
            line(0.20f, 0.68f, 0.80f, 0.68f)
            line(0.5f, 0.68f, 0.5f, 0.92f)
        }
        "bow" -> {
            drawArc(tint, -70f, 140f, false, topLeft = o(0.22f, 0.06f), size = sz(0.60f, 0.88f), style = stroke)
            line(0.56f, 0.10f, 0.56f, 0.90f, w = sw * 0.4f)
            line(0.20f, 0.50f, 0.86f, 0.50f, w = sw * 0.7f)
        }
        "staff" -> {
            line(0.36f, 0.90f, 0.60f, 0.24f, w = sw * 1.2f)
            drawCircle(fill, radius = s * 0.13f, center = o(0.64f, 0.20f))
            drawCircle(tint, radius = s * 0.13f, center = o(0.64f, 0.20f), style = stroke)
        }
        "spear" -> {
            line(0.28f, 0.90f, 0.70f, 0.30f, w = sw * 1.1f)
            val tip = path {
                moveTo(0.86f * s, 0.08f * s); lineTo(0.66f * s, 0.22f * s)
                lineTo(0.76f * s, 0.38f * s); close()
            }
            fillStroke(tip)
        }
        "knuckle" -> {
            drawRoundRect(fill, o(0.18f, 0.40f), sz(0.64f, 0.34f), CornerRadius(s * 0.12f))
            drawRoundRect(tint, o(0.18f, 0.40f), sz(0.64f, 0.34f), CornerRadius(s * 0.12f), style = stroke)
            for (x in listOf(0.30f, 0.42f, 0.54f, 0.66f)) drawCircle(tint, radius = s * 0.055f, center = o(x, 0.32f))
        }
        "ether" -> {
            val p = path {
                moveTo(0.5f * s, 0.08f * s); lineTo(0.86f * s, 0.5f * s)
                lineTo(0.5f * s, 0.92f * s); lineTo(0.14f * s, 0.5f * s); close()
            }
            fillStroke(p)
            drawCircle(tint, radius = s * 0.12f, center = o(0.5f, 0.5f), style = Stroke(width = sw * 0.7f))
        }
        "head" -> {
            val p = path {
                moveTo(0.20f * s, 0.78f * s); lineTo(0.20f * s, 0.46f * s)
                quadraticBezierTo(0.50f * s, 0.06f * s, 0.80f * s, 0.46f * s)
                lineTo(0.80f * s, 0.78f * s); close()
            }
            fillStroke(p)
            line(0.32f, 0.56f, 0.68f, 0.56f, w = sw * 0.7f)
        }
        "body" -> {
            val p = path {
                moveTo(0.32f * s, 0.14f * s); lineTo(0.68f * s, 0.14f * s)
                lineTo(0.86f * s, 0.36f * s); lineTo(0.74f * s, 0.48f * s)
                lineTo(0.74f * s, 0.86f * s); lineTo(0.26f * s, 0.86f * s)
                lineTo(0.26f * s, 0.48f * s); lineTo(0.14f * s, 0.36f * s); close()
            }
            fillStroke(p)
            line(0.5f, 0.14f, 0.5f, 0.86f, w = sw * 0.6f)
        }
        "arm" -> {
            drawRoundRect(fill, o(0.26f, 0.26f), sz(0.48f, 0.50f), CornerRadius(s * 0.10f))
            drawRoundRect(tint, o(0.26f, 0.26f), sz(0.48f, 0.50f), CornerRadius(s * 0.10f), style = stroke)
            line(0.34f, 0.42f, 0.66f, 0.42f, w = sw * 0.6f)
            line(0.34f, 0.56f, 0.66f, 0.56f, w = sw * 0.6f)
        }
        "leg" -> {
            val p = path {
                moveTo(0.30f * s, 0.14f * s); lineTo(0.58f * s, 0.14f * s)
                lineTo(0.58f * s, 0.58f * s); lineTo(0.86f * s, 0.70f * s)
                lineTo(0.86f * s, 0.86f * s); lineTo(0.30f * s, 0.86f * s); close()
            }
            fillStroke(p)
        }
        else -> {
            drawCircle(fill, radius = s * 0.30f, center = o(0.5f, 0.5f))
            drawCircle(tint, radius = s * 0.30f, center = o(0.5f, 0.5f), style = stroke)
            drawCircle(tint, radius = s * 0.10f, center = o(0.5f, 0.5f))
        }
    }
}
