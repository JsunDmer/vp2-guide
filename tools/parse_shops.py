# -*- coding: utf-8 -*-
"""从天幻网 VP2 专题页面解析各城镇商店交易品与合成品，生成 tools/shop_data.py。

用法：
    mkdir -p tools/raw/ffsky
    for p in item weapon_1 weapon_2 weapon_3 weapon_4 weapon_5 helm defend armguard kneepad accessories accessories_ws produce; do
      curl -sS -o tools/raw/ffsky/$p.htm http://vp2.ffsky.cn/$p.htm; done
    python3 tools/parse_shops.py      # 写出 tools/shop_data.py
"""
import os, re, html, json, collections, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'raw', 'ffsky')
DATA = os.path.normpath(os.path.join(HERE, '..', 'app', 'src', 'main', 'assets', 'data'))
sys.path.insert(0, HERE)
import enemy_cn as ec
import han_item_cn as hc

eq = json.load(open(os.path.join(DATA, 'equipment.json'), encoding='utf-8'))['items']
by_jp = {}
for x in eq:
    by_jp.setdefault(x['jp'], x)

JP_ALIAS = {
    'コンポジットボウ': 'コンポジットロング',
    'シンクレアサーベル': 'シンクレアーサーベル',
    '腐った棍棒': '腐ったこん棒',
}

def norm_jp(jp):
    jp = jp.strip()
    return JP_ALIAS.get(jp, jp)

def item_cn(jp):
    jp = norm_jp(jp)
    # 汉化合成表优先于旧装备表里的直译。
    if jp in hc.ITEM_CN:
        return hc.ITEM_CN[jp]
    x = by_jp.get(jp)
    if x:
        return x['cn']
    return ec.item_cn(jp)

def price_of(jp):
    jp = norm_jp(jp)
    x = by_jp.get(jp)
    if x:
        s = x.get('stats', '') or ''
        m = re.search(r'(\d+)\s*OTH', s)
        if m:
            return m.group(1)
        g = x.get('get', '') or ''
        for seg in re.split(r'[/／]', g):
            seg = seg.strip()
            if seg.startswith('店：'):
                m = re.search(r'(\d+)\s*OTH', seg)
                if m:
                    return m.group(1)
            elif seg.startswith('得：') and '～' not in seg:
                m = re.search(r'（[^）]*?(\d+)\s*OTH', seg)
                if m:
                    return m.group(1)
    return ''

# ---------- town name maps ----------
FF_TOWN = {
    '港町ゾルデ': '港镇佐鲁迪',
    'ディパン城下町': '迪邦城下町',
    'コリアンドル村': '柯里安托鲁村',
    'ヴィルノア': '维尔诺亚',
    'カルスタッド': '卡尔斯塔德',
    'クレルモンフェラン': '克莱尔蒙费朗',
    'アスガルド': '阿斯加德',
}
ALL_TOWNS = list(FF_TOWN.values())

# sellers collected separately from towns
# key = (town_cn, shop_name)
shops = collections.OrderedDict()

def shop_entry(town, shop_name):
    key = (town, shop_name)
    if key not in shops:
        shops[key] = {'town': town, 'name': shop_name, 'goods': [], 'recipes': []}
    return shops[key]

def add_good(town, shop_name, jp, cat, price=None):
    jp = norm_jp(jp)
    cn = item_cn(jp)
    if not cn:
        print('NO_CN', town, shop_name, cat, jp)
        return
    e = shop_entry(town, shop_name)
    if any(g['jp'] == jp and g['cat'] == cat for g in e['goods']):
        return
    if price is None:
        price = price_of(jp)
    e['goods'].append({'cn': cn, 'jp': jp, 'cat': cat, 'price': price})

def add_recipe(town, shop_name, jp, mats, price=None):
    jp = norm_jp(jp)
    cn = item_cn(jp)
    if not cn:
        print('NO_CN recipe', town, shop_name, jp)
        return
    e = shop_entry(town, shop_name)
    if any(r['jp'] == jp for r in e['recipes']):
        return
    if price is None:
        price = price_of(jp)
    e['recipes'].append({'cn': cn, 'jp': jp, 'price': price, 'mats': mats})

# ---------- equipment pages: [店] tags ----------
def parse_equip_pages():
    pages = [('weapon_1', '武器'), ('weapon_2', '武器'), ('weapon_3', '武器'),
             ('weapon_4', '武器'), ('weapon_5', '武器'),
             ('helm', '防具'), ('defend', '防具'), ('armguard', '防具'), ('kneepad', '防具')]
    for page, cat in pages:
        s = open(os.path.join(RAW, page + '.htm'), encoding='utf-8', errors='replace').read()
        body = s[s.find('专题内容开始'):s.find('专题内容结束')]
        parts = re.split(r'<h3[^>]*>(.*?)</h3>', body, flags=re.S)
        for idx in range(1, len(parts), 2):
            name = html.unescape(re.sub(r'<[^>]+>', '', parts[idx])).strip()
            block = parts[idx + 1]
            jp = name.split('|')[0].strip()
            m = re.search(r'入手(?:方法)?</td>\s*<td[^>]*>(.*?)</td>', block, flags=re.S)
            if not m:
                continue
            v = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1))).strip()
            if '[店]' not in v:
                continue
            for seg in re.split(r'[,，、]', v):
                seg = seg.strip()
                if not seg.startswith('[店]'):
                    continue
                raw = seg[3:].strip()
                if raw == '行商人':
                    # 行商人商品在柯里安托鲁村、维尔诺亚两处出现
                    for t in ('柯里安托鲁村', '维尔诺亚'):
                        add_good(t, '行商人', jp, cat)
                elif raw == 'アスガルド行商人':
                    add_good('阿斯加德', '阿斯加德行商人', jp, cat)
                else:
                    town = FF_TOWN.get(raw)
                    if not town:
                        print('UNKNOWN town', raw, jp)
                        continue
                    add_good(town, '本镇商店', jp, cat)

# ---------- colored accessories (accessories.htm) ----------
def parse_accessories():
    s = open(os.path.join(RAW, 'accessories.htm'), encoding='utf-8', errors='replace').read()
    body = s[s.find('专题内容开始'):s.find('专题内容结束')]
    rows = re.findall(r'<tr>(.*?)</tr>', body, flags=re.S)
    cur = None
    for r in rows:
        cells = [html.unescape(re.sub(r'<[^>]+>', ' ', c)).strip() for c in re.split(r'<td[^>]*>', r)[1:]]
        txt = html.unescape(re.sub(r'<[^>]+>', ' ', r)).strip()
        if len(cells) >= 3 and cells[0] == '' and cells[1] and not cells[1].startswith('入手'):
            cur = cells[1]
        if '入手' in txt and '店' in txt and cur:
            m = re.search(r'【店】(.+?)(?:\s+(\d+)\s*OTH)?$', txt)
            if not m:
                continue
            price = m.group(2) or ''
            shops_text = m.group(1)
            for t in re.split(r'[、/]', shops_text):
                t = t.strip()
                if t == '行商人':
                    for town in ('柯里安托鲁村', '维尔诺亚'):
                        add_good(town, '行商人', cur, '饰品', price)
                elif t in FF_TOWN:
                    add_good(FF_TOWN[t], '本镇商店', cur, '饰品', price)
                else:
                    print('ACC town?', t, cur)

# ---------- colorless accessories (accessories_ws.htm) ----------
def parse_accessories_ws():
    s = open(os.path.join(RAW, 'accessories_ws.htm'), encoding='utf-8', errors='replace').read()
    body = s[s.find('专题内容开始'):s.find('专题内容结束')]
    for t in re.findall(r'<table[^>]*class="danxiantable"[^>]*>(.*?)</table>', body, flags=re.S):
        txt = html.unescape(re.sub(r'<[^>]+>', ' ', t)).strip()
        m = re.search(r'名称\s+(\S+)\s+效果', txt)
        if not m or '[店]' not in txt:
            continue
        jp = m.group(1).strip()
        for mm in re.finditer(r'\[店\]([^\s\[]+)', txt):
            raw = mm.group(1)
            if raw.startswith('行商人'):
                # 行商人（精霊の森）同样按行商人处理
                for town in ('柯里安托鲁村', '维尔诺亚'):
                    add_good(town, '行商人', jp, '饰品')
            elif raw == 'アスカルド行商人' or raw == 'アスガルド行商人':
                add_good('阿斯加德', '阿斯加德行商人', jp, '饰品')
            elif raw in FF_TOWN:
                add_good(FF_TOWN[raw], '本镇商店', jp, '饰品')
            else:
                print('WS town?', raw, jp)

# ---------- consumables item.htm ----------
def parse_consumables():
    s = open(os.path.join(RAW, 'item.htm'), encoding='utf-8', errors='replace').read()
    body = s[s.find('专题内容开始'):s.find('专题内容结束')]
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', body, flags=re.S)
    for r in rows:
        cells = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip()
                 for c in re.split(r'<td[^>]*>', r)[1:]]
        if len(cells) != 4:
            continue
        jp = cells[0].split(' ')[0]
        if jp == '名称':
            continue
        cn = item_cn(jp)
        if not cn:
            continue
        src = cells[3]
        price = cells[1] if cells[1] not in ('-', '') else ''
        def addc(town, shop_name='本镇商店'):
            add_good(town, shop_name, jp, '消耗品', price)
        if '全部商店' in src:
            for t in ALL_TOWNS:
                if 'ディパン除外' in src and t == '迪邦城下町':
                    continue
                addc(t)
            for t in ('柯里安托鲁村', '维尔诺亚'):
                addc(t, '行商人')
        for mm in re.finditer(r'【店】([^\s【】]+)', src):
            for t in re.split(r'[/／]', mm.group(1)):
                t = t.strip()
                if t == '行商人':
                    for town in ('柯里安托鲁村', '维尔诺亚'):
                        addc(town, '行商人')
                elif t in FF_TOWN:
                    addc(FF_TOWN[t])
                else:
                    print('ITEM town?', t, jp)

# ---------- recipes produce.htm ----------
def parse_recipes():
    s = open(os.path.join(RAW, 'produce.htm'), encoding='utf-8', errors='replace').read()
    body = s[s.find('专题内容开始'):s.find('专题内容结束')]
    tables = re.findall(r'<table[^>]*class="danxiantable"[^>]*>(.*?)</table>', body, flags=re.S)
    for t in tables:
        rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t, flags=re.S)
        d = {'mats': []}
        for r in rows:
            cells = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip()
                     for c in re.split(r'<t[dh][^>]*>', r)[1:]]
            if not cells:
                continue
            if cells[0] == '名称' and len(cells) > 1 and '|' in cells[1]:
                d['jp'] = cells[1].split('|')[0].strip()
            elif cells[0] == '做成场所' and len(cells) > 1 and cells[1] != '制作该物品的商店或者行商人所在地':
                d['place'] = cells[1]
            elif cells[0].startswith('材料'):
                d['mats'].append(cells[1:])
        if 'jp' not in d or 'place' not in d:
            continue
        mats = []
        for m in d['mats']:
            raw = m[0].strip()
            mm = re.match(r'^(.*?)\((\d+)\)$', raw)
            if mm:
                name, num = mm.group(1).strip(), mm.group(2)
            else:
                name, num = raw, '1'
            cn = item_cn(name)
            if not cn:
                print('RECIPE mat?', name, 'in', d['jp'])
                cn = name
            mats.append('%s×%s' % (cn, num))
        places = [p.strip() for p in re.split(r'\s*/\s*', d['place'])]
        for p in places:
            if p == '行商人':
                for town in ('柯里安托鲁村', '维尔诺亚'):
                    add_recipe(town, '行商人', d['jp'], mats)
            elif p == 'アスガルド行商人':
                add_recipe('阿斯加德', '阿斯加德行商人', d['jp'], mats)
            elif p == 'コリアンドル村行商人':
                for town in ('柯里安托鲁村', '维尔诺亚'):
                    add_recipe(town, '行商人', d['jp'], mats)
            elif p in FF_TOWN:
                add_recipe(FF_TOWN[p], '本镇商店', d['jp'], mats)
            else:
                print('RECIPE place?', p, d['jp'])

parse_equip_pages()
parse_accessories()
parse_accessories_ws()
parse_consumables()
parse_recipes()

# group by town in fixed order
by_town = collections.OrderedDict((t, []) for t in ALL_TOWNS)
for e in shops.values():
    by_town[e['town']].append({'name': e['name'], 'goods': e['goods'], 'recipes': e['recipes']})

# ---------- emit shop_data.py ----------
out = os.path.join(HERE, 'shop_data.py')
with open(out, 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n')
    f.write('"""各城镇商店交易品与合成品（自动生成，勿手改）。\n\n')
    f.write('数据源：天幻网 VP2 专题（vp2.ffsky.cn）快照 tools/raw/ffsky/，抓取日期 2026-12-27。\n')
    f.write('  · weapon_1..5 / helm / defend / armguard / kneepad / accessories / accessories_ws → [店] 入手标签\n')
    f.write('  · item.htm → 消耗品【店】入手场所\n')
    f.write('  · produce.htm → 做成场所与所需材料\n')
    f.write('字段：town → [ {name 商店名, goods [cn,jp,cat,price], recipes [cn,jp,price,mats]} ]\n')
    f.write('「行商人」按攻略记载在柯里安托鲁村、维尔诺亚两处出现；阿斯加德行商人归在阿斯加德。\n"""\n\n')
    f.write('SHOPS = {\n')
    for town, lst in by_town.items():
        f.write('    %r: [\n' % town)
        for e in lst:
            f.write('        {\'name\': %r,\n' % e['name'])
            f.write('         \'goods\': [\n')
            for g in e['goods']:
                f.write('             %r,\n' % g)
            f.write('         ],\n')
            f.write('         \'recipes\': [\n')
            for r in e['recipes']:
                f.write('             %r,\n' % r)
            f.write('         ]},\n')
        f.write('    ],\n')
    f.write('}\n')

# report
total_g = total_r = 0
for town, lst in by_town.items():
    g = sum(len(e['goods']) for e in lst)
    r = sum(len(e['recipes']) for e in lst)
    total_g += g; total_r += r
    print('%-8s shops=%d goods=%d recipes=%d' % (town, len(lst), g, r), [(e['name'], len(e['goods']), len(e['recipes'])) for e in lst])
print('wrote', out, 'total goods', total_g, 'recipes', total_r)
