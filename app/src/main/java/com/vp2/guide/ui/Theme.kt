package com.vp2.guide.ui

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

// 深蓝底、银白正文、香槟金只用于标题与交互；符文色留给资料本身。
val Gold = Color(0xFFDDBD7D)
val BgDeep = Color(0xFF080D16)
val Bg = Color(0xFF0D1420)
val PanelBg = Color(0xFF151F30)
val PanelHi = Color(0xFF1C2A3E)
val Line = Color(0xFF304159)
val InkMain = Color(0xFFEDF2F9)
val InkSub = Color(0xFFCCD7E7)
val InkDim = Color(0xFFA1B0C7)
val InkFaint = Color(0xFF8999B4)

private val vp2Scheme = darkColorScheme(
    primary = Gold,
    onPrimary = Color(0xFF1A1408),
    secondary = Color(0xFF8FD0FF),
    background = Bg,
    onBackground = InkMain,
    surface = PanelBg,
    onSurface = InkMain,
    surfaceVariant = PanelHi,
    onSurfaceVariant = InkSub,
    outline = Line,
    outlineVariant = Line.copy(alpha = 0.65f)
)

/** 全站阅读层级：中文正文以 14sp 起步，弱化信息也不低于 12sp。 */
val AppTypography = Typography(
    displaySmall = TextStyle(
        fontFamily = FontFamily.Serif,
        fontSize = 25.sp,
        lineHeight = 34.sp,
        fontWeight = FontWeight.SemiBold,
        color = InkMain
    ),
    headlineSmall = TextStyle(
        fontFamily = FontFamily.Serif,
        fontSize = 22.sp,
        lineHeight = 30.sp,
        fontWeight = FontWeight.SemiBold,
        color = InkMain
    ),
    titleLarge = TextStyle(
        fontFamily = FontFamily.Serif,
        fontSize = 20.sp,
        lineHeight = 28.sp,
        fontWeight = FontWeight.SemiBold,
        color = Gold
    ),
    titleMedium = TextStyle(
        fontSize = 16.sp,
        lineHeight = 23.sp,
        fontWeight = FontWeight.SemiBold,
        color = InkMain
    ),
    titleSmall = TextStyle(
        fontSize = 14.sp,
        lineHeight = 21.sp,
        fontWeight = FontWeight.SemiBold,
        color = Gold
    ),
    bodyLarge = TextStyle(fontSize = 15.sp, lineHeight = 23.sp, color = InkSub),
    bodyMedium = TextStyle(fontSize = 14.sp, lineHeight = 21.sp, color = InkSub),
    bodySmall = TextStyle(fontSize = 12.sp, lineHeight = 18.sp, color = InkDim),
    labelLarge = TextStyle(fontSize = 14.sp, lineHeight = 20.sp, fontWeight = FontWeight.Medium),
    labelMedium = TextStyle(fontSize = 12.sp, lineHeight = 18.sp, fontWeight = FontWeight.Medium),
    labelSmall = TextStyle(fontSize = 12.sp, lineHeight = 18.sp, color = InkDim)
)

@Composable
fun Vp2Theme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = vp2Scheme, typography = AppTypography, content = content)
}

/** 职业配色只用于职业标识，不作为整段正文的阅读色。 */
fun classColor(cls: String): Color = when {
    cls.startsWith("轻") -> Color(0xFF8FD0FF)
    cls.startsWith("重") -> Color(0xFFFF9F7A)
    cls.startsWith("弓") -> Color(0xFFA9E08A)
    cls.startsWith("魔") -> Color(0xFFD5A8FF)
    cls.startsWith("枪") -> Color(0xFFFFD479)
    else -> Color(0xFFB9C4D8)
}
