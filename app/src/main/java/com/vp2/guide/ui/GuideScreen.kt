package com.vp2.guide.ui

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Block
import com.vp2.guide.data.Section

@Composable
fun GuideScreen(
    title: String,
    sub: String,
    sections: List<Section>,
    tabs: List<String> = emptyList(),
    tabIndex: Int = 0,
    onTab: ((Int) -> Unit)? = null
) {
    LazyColumn(modifier = Modifier.fillMaxSize()) {
        item { ScreenHeader(title, sub) }
        if (tabs.isNotEmpty() && onTab != null) {
            item {
                Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 4.dp)) {
                    tabs.forEachIndexed { i, t ->
                        Chip(text = t, selected = tabIndex == i) { onTab?.invoke(i) }
                    }
                }
            }
        }
        sections.forEach { s ->
            item {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    SectionTitle(s.title, s.sub)
                    s.blocks.forEach { b -> RenderBlock(b) }
                }
            }
        }
        item { Spacer(Modifier.height(28.dp)) }
    }
}

@Composable
private fun RenderBlock(b: Block) {
    when (b) {
        is Block.P -> {
            Text(
                b.text,
                color = InkSub,
                fontSize = 12.5.sp,
                lineHeight = 19.sp,
                modifier = Modifier.padding(bottom = 8.dp)
            )
        }

        is Block.Bullets -> {
            b.items.forEach { t ->
                Row(modifier = Modifier.padding(bottom = 6.dp)) {
                    Text("•", color = Gold, fontSize = 12.5.sp, modifier = Modifier.width(12.dp))
                    Text(t, color = InkSub, fontSize = 12.5.sp, lineHeight = 19.sp)
                }
            }
            Spacer(Modifier.height(4.dp))
        }

        is Block.Kv -> {
            b.items.forEach { p ->
                Panel(modifier = Modifier.padding(bottom = 8.dp)) {
                    Text(p.first, color = Gold, fontSize = 12.5.sp, fontWeight = FontWeight.Bold)
                    Text(
                        p.second,
                        color = InkSub,
                        fontSize = 12.sp,
                        lineHeight = 18.sp,
                        modifier = Modifier.padding(top = 4.dp)
                    )
                }
            }
        }

        is Block.Tbl -> {
            b.rows.forEach { row ->
                Panel(modifier = Modifier.padding(bottom = 8.dp)) {
                    val first = row.firstOrNull() ?: ""
                    Text(first, color = InkMain, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                    for (i in 1 until row.size) {
                        val h = b.headers.getOrNull(i) ?: ""
                        if (row[i].isNotBlank() && row[i] != "—") {
                            InfoRow(h, row[i], 62)
                        }
                    }
                }
            }
        }
    }
}
