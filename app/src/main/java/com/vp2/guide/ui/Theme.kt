package com.vp2.guide.ui

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

val Gold = Color(0xFFD8B465)
val BgDeep = Color(0xFF0A0E18)
val Bg = Color(0xFF0D1220)
val PanelBg = Color(0xFF141B2D)
val PanelHi = Color(0xFF1D2942)
val Line = Color(0xFF2A3550)
val InkMain = Color(0xFFE8EEF8)
val InkSub = Color(0xFFC6D2E6)
val InkDim = Color(0xFF93A1BD)
val InkFaint = Color(0xFF6E7C99)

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
    outline = Line
)

@Composable
fun Vp2Theme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = vp2Scheme, content = content)
}

/** 职业配色 */
fun classColor(cls: String): Color = when {
    cls.startsWith("轻") -> Color(0xFF8FD0FF)
    cls.startsWith("重") -> Color(0xFFFF9F7A)
    cls.startsWith("弓") -> Color(0xFFA9E08A)
    cls.startsWith("魔") -> Color(0xFFD5A8FF)
    cls.startsWith("枪") -> Color(0xFFFFD479)
    else -> Color(0xFFB9C4D8)
}
