package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** 敌人表的 OTH 列被站点塞了「数值 / ※说明文字」，UI 只显示数值部分 */
fun othNum(s: String): String = s.substringBefore("/").trim()

@Composable
fun ScreenHeader(title: String, sub: String, right: String = "") {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(start = 16.dp, end = 16.dp, top = 12.dp, bottom = 6.dp),
        verticalAlignment = androidx.compose.ui.Alignment.Bottom,
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Column(modifier = Modifier.weight(1f)) {
            Text(title, color = Gold, fontSize = 20.sp, fontWeight = FontWeight.Bold)
            if (sub.isNotEmpty()) {
                Text(sub, color = InkFaint, fontSize = 11.sp, letterSpacing = 1.2.sp)
            }
        }
        if (right.isNotEmpty()) {
            Text(right, color = InkDim, fontSize = 12.sp)
        }
    }
}

/** 统一的空结果提示：列表筛完没有命中时显示，避免出现一片空白 */
@Composable
fun EmptyState(text: String) {
    Column(
        modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 28.dp),
        horizontalAlignment = androidx.compose.ui.Alignment.CenterHorizontally
    ) {
        Text(text, color = InkFaint, fontSize = 13.sp)
        Text("换个关键词或清除筛选再试", color = InkFaint.copy(alpha = 0.75f), fontSize = 11.sp,
            modifier = Modifier.padding(top = 4.dp))
    }
}

@Composable
fun Chip(text: String, selected: Boolean, accent: Color = Gold, onClick: () -> Unit) {
    val bg = if (selected) accent else Color.Transparent
    val fg = if (selected) Color(0xFF0D1220) else InkDim
    Surface(
        shape = RoundedCornerShape(50),
        color = bg,
        border = BorderStroke(1.dp, if (selected) accent else Line),
        modifier = Modifier.padding(end = 8.dp).clickable { onClick() }
    ) {
        Text(
            text = text,
            color = fg,
            fontSize = 12.sp,
            modifier = Modifier.padding(horizontal = 13.dp, vertical = 6.dp)
        )
    }
}

@Composable
fun Pill(text: String, color: Color) {
    Surface(
        shape = RoundedCornerShape(50),
        color = color.copy(alpha = 0.12f),
        border = BorderStroke(1.dp, color.copy(alpha = 0.45f))
    ) {
        Text(
            text = text,
            color = color,
            fontSize = 11.5.sp,
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 1.5.dp)
        )
    }
}

@Composable
fun Panel(
    modifier: Modifier = Modifier,
    accent: Color = Line,
    content: @Composable () -> Unit
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = PanelBg.copy(alpha = 0.75f),
        border = BorderStroke(1.dp, accent),
        modifier = modifier.fillMaxWidth()
    ) {
        Column(modifier = Modifier.padding(14.dp)) { content() }
    }
}

/** 左标签右内容的一行 */
@Composable
fun InfoRow(label: String, value: String, labelWidth: Int = 92) {
    if (value.isBlank() || value == "—") return
    Row(modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
        Text(
            text = label,
            color = InkFaint,
            fontSize = 12.5.sp,
            modifier = Modifier.width(labelWidth.dp)
        )
        Text(text = value, color = InkSub, fontSize = 12.5.sp, lineHeight = 18.sp)
    }
}

@Composable
fun NoteBox(text: String) {
    Surface(
        shape = RoundedCornerShape(6.dp),
        color = Gold.copy(alpha = 0.07f),
        border = BorderStroke(1.dp, Gold.copy(alpha = 0.25f)),
        modifier = Modifier.fillMaxWidth().padding(top = 10.dp)
    ) {
        Text(
            text = text,
            color = InkSub,
            fontSize = 12.5.sp,
            lineHeight = 19.sp,
            modifier = Modifier.padding(11.dp)
        )
    }
}

@Composable
fun SectionTitle(text: String, sub: String = "") {
    Column(modifier = Modifier.fillMaxWidth().padding(top = 18.dp, bottom = 8.dp)) {
        Text(text, color = Gold, fontSize = 16.sp, fontWeight = FontWeight.Bold)
        if (sub.isNotEmpty()) {
            Text(sub, color = InkFaint, fontSize = 11.sp, letterSpacing = 1.6.sp)
        }
        Column(
            modifier = Modifier
                .padding(top = 6.dp)
                .fillMaxWidth(0.35f)
                .background(Gold.copy(alpha = 0.5f))
                .padding(top = 0.7.dp)
        ) {}
    }
}

@Composable
fun BackBar(text: String, onBack: () -> Unit) {
    Surface(
        color = Color.Transparent,
        modifier = Modifier.fillMaxWidth().clickable { onBack() }
    ) {
        Text(
            text = "←  $text",
            color = Gold,
            fontSize = 13.sp,
            modifier = Modifier.padding(start = 16.dp, top = 10.dp, bottom = 4.dp)
        )
    }
}
