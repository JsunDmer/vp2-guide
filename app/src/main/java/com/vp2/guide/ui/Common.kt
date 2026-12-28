package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.ChevronRight
import androidx.compose.material.icons.filled.Close
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Surface
import androidx.compose.material3.Tab
import androidx.compose.material3.TabRow
import androidx.compose.material3.TabRowDefaults
import androidx.compose.material3.TabRowDefaults.tabIndicatorOffset
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** 敌人表的 OTH 列被站点塞了「数值 / ※说明文字」，UI 只显示数值部分 */
fun othNum(s: String): String = s.substringBefore("/").trim()

@Composable
fun ScreenHeader(title: String, sub: String, right: String = "") {
    Row(
        modifier = Modifier.fillMaxWidth().padding(start = 16.dp, end = 16.dp, top = 14.dp, bottom = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Column(modifier = Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.titleLarge)
            if (sub.isNotEmpty()) {
                Text(sub, color = InkDim, style = MaterialTheme.typography.bodySmall, letterSpacing = 0.2.sp)
            }
        }
        if (right.isNotEmpty()) {
            Text(right, color = InkDim, style = MaterialTheme.typography.bodySmall)
        }
    }
}

/** 页面切换和资料筛选采用不同形态：Tab 管导航，Chip 管筛选，减少多层按钮的混淆。 */
@Composable
fun SectionTabs(labels: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    TabRow(
        selectedTabIndex = selected.coerceIn(0, labels.lastIndex),
        containerColor = Color.Transparent,
        contentColor = Gold,
        indicator = { positions ->
            if (positions.isNotEmpty()) {
                TabRowDefaults.SecondaryIndicator(
                    modifier = Modifier.tabIndicatorOffset(positions[selected.coerceIn(0, positions.lastIndex)]),
                    color = Gold
                )
            }
        },
        divider = {}
    ) {
        labels.forEachIndexed { index, label ->
            Tab(
                selected = index == selected,
                onClick = { onSelect(index) },
                selectedContentColor = Gold,
                unselectedContentColor = InkDim,
                text = { Text(label, style = MaterialTheme.typography.labelLarge, maxLines = 1) }
            )
        }
    }
}

/** 搜索与筛选固定在列表上方，清除按钮保留 48dp 触控区域。 */
@Composable
fun SearchField(
    query: String,
    onQuery: (String) -> Unit,
    placeholder: String,
    modifier: Modifier = Modifier
) {
    OutlinedTextField(
        value = query,
        onValueChange = onQuery,
        singleLine = true,
        textStyle = MaterialTheme.typography.bodyMedium.copy(color = InkMain),
        placeholder = { Text(placeholder, style = MaterialTheme.typography.bodySmall, color = InkDim, maxLines = 1) },
        trailingIcon = {
            if (query.isNotEmpty()) {
                IconButton(onClick = { onQuery("") }, modifier = Modifier.size(48.dp)) {
                    Icon(Icons.Default.Close, contentDescription = "清除搜索", tint = Gold)
                }
            }
        },
        shape = RoundedCornerShape(12.dp),
        colors = OutlinedTextFieldDefaults.colors(
            focusedBorderColor = Gold,
            unfocusedBorderColor = Line,
            focusedContainerColor = PanelBg.copy(alpha = 0.6f),
            unfocusedContainerColor = PanelBg.copy(alpha = 0.4f),
            cursorColor = Gold
        ),
        modifier = modifier.fillMaxWidth().padding(horizontal = 16.dp)
    )
}

@Composable
fun EmptyState(text: String) {
    Column(
        modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 32.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text, color = InkSub, style = MaterialTheme.typography.bodyMedium)
        Text("换个关键词或清除筛选再试", color = InkDim, style = MaterialTheme.typography.bodySmall,
            modifier = Modifier.padding(top = 6.dp))
    }
}

@Composable
fun Chip(text: String, selected: Boolean, accent: Color = Gold, onClick: () -> Unit) {
    Surface(
        shape = RoundedCornerShape(50),
        color = if (selected) accent else PanelBg.copy(alpha = 0.35f),
        border = BorderStroke(1.dp, if (selected) accent else Line),
        modifier = Modifier.padding(end = 8.dp).heightIn(min = 40.dp).clickable { onClick() }
    ) {
        Text(
            text = text,
            color = if (selected) Bg else InkSub,
            style = MaterialTheme.typography.labelMedium,
            modifier = Modifier.padding(horizontal = 14.dp, vertical = 9.dp)
        )
    }
}

@Composable
fun Pill(text: String, color: Color) {
    Surface(
        shape = RoundedCornerShape(6.dp),
        color = color.copy(alpha = 0.12f),
        border = BorderStroke(1.dp, color.copy(alpha = 0.4f))
    ) {
        Text(text = text, color = color, style = MaterialTheme.typography.labelSmall,
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp))
    }
}

@Composable
fun Panel(
    modifier: Modifier = Modifier,
    accent: Color = Color.Transparent,
    content: @Composable ColumnScope.() -> Unit
) {
    Surface(
        shape = RoundedCornerShape(12.dp),
        color = PanelBg,
        border = if (accent == Color.Transparent) null else BorderStroke(1.dp, accent),
        modifier = modifier.fillMaxWidth()
    ) {
        Column(modifier = Modifier.padding(14.dp), content = content)
    }
}

/** 列表卡与详情分组共享相同的表面、圆角和内边距，避免每页各自发明样式。 */
@Composable
fun ListCard(modifier: Modifier = Modifier, accent: Color = Color.Transparent, onClick: (() -> Unit)? = null, content: @Composable ColumnScope.() -> Unit) {
    val clickableModifier = if (onClick != null) Modifier.clickable { onClick() } else Modifier
    Panel(modifier = modifier.padding(horizontal = 16.dp, vertical = 4.dp).then(clickableModifier), accent = accent, content = content)
}

@Composable
fun DetailArrow(description: String = "查看详情") {
    Icon(Icons.Default.ChevronRight, contentDescription = description, tint = Gold, modifier = Modifier.size(24.dp))
}

@Composable
fun InfoRow(label: String, value: String, labelWidth: Int = 92) {
    if (value.isBlank() || value == "—") return
    Row(modifier = Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.Top) {
        Text(text = label, color = InkDim, style = MaterialTheme.typography.bodySmall,
            modifier = Modifier.width(labelWidth.dp).padding(top = 2.dp))
        Text(text = value, color = InkSub, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.weight(1f))
    }
}

@Composable
fun NoteBox(text: String) {
    Surface(
        shape = RoundedCornerShape(8.dp),
        color = Gold.copy(alpha = 0.08f),
        border = BorderStroke(1.dp, Gold.copy(alpha = 0.3f)),
        modifier = Modifier.fillMaxWidth().padding(top = 10.dp)
    ) {
        Text(text = text, color = InkSub, style = MaterialTheme.typography.bodyMedium,
            modifier = Modifier.padding(12.dp))
    }
}

@Composable
fun SectionTitle(text: String, sub: String = "") {
    Column(modifier = Modifier.fillMaxWidth().padding(top = 20.dp, bottom = 9.dp)) {
        Text(text, style = MaterialTheme.typography.titleMedium, color = Gold)
        if (sub.isNotEmpty()) {
            Text(sub, color = InkDim, style = MaterialTheme.typography.bodySmall)
        }
        Column(
            modifier = Modifier.padding(top = 7.dp).width(40.dp).height(1.dp).background(Gold.copy(alpha = 0.65f))
        ) {}
    }
}

@Composable
fun BackBar(text: String, onBack: () -> Unit) {
    Row(
        modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable { onBack() }.padding(horizontal = 6.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        IconButton(onClick = onBack, modifier = Modifier.size(40.dp)) {
            Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = text, tint = Gold)
        }
        Text(text = text, color = Gold, style = MaterialTheme.typography.bodyMedium)
    }
}
