# -*- coding: utf-8 -*-
"""生成《北欧女神2：希尔梅莉亚》英灵资料集（HTML + CSV）"""
import csv, html, os

# 职业代号
L, H, A, M = "轻战士", "重战士", "弓战士", "魔术师"

D = [
 dict(cn="米特拉", en="Mithra", jp="ミトラ", cls=M, dun="丧失之森",
      relic="通往王家地下道入口前的小水池（剧情事件，无选择）", prob="100%",
      after="丧失之森", items=("米特拉圣水", "—", "米特拉圣水"),
      skill="破防强化（Break Up）", resist="炎・冰 +20%，雷・暗 −20%",
      gm="潮汐（Tidal Wave／冰）", conv="—", year="112 – 146",
      note="唯一必得，没有挑选余地。早期能当第三段决之技连携的唯一手段，兼主力补师。"),
 dict(cn="希尔菲德", en="Sylphide", jp="シルフィード", cls=L, dun="王家地下道",
      relic="介绍英灵系统的信息点过桥后", prob="50%",
      after="科里安多鲁村・民家", items=("50000 OTH", "—", "—"),
      skill="道具不消耗AP（Free Item）", resist="圣・暗 +20%，其余 −10%",
      gm="—", conv="迪恩、基尔姆", year="565 – 599",
      note="前期回复与辅助魔法很实用，配合『虚招』输出也不差；回馈只有钱。"),
 dict(cn="莉雪露", en="Richelle", jp="リシェル", cls=L, dun="王家地下道",
      relic="同上（同一遗物）", prob="25%",
      after="科里安多鲁村・民家", items=("识者的经验", "—", "—"),
      skill="倒地也可回避防御（Reflex Movement）", resist="圣 +20%，暗 −20%",
      gm="—", conv="卡农、弗劳迪尔", year="550 – 577",
      note="三人中初始数值最高，回馈『识者的经验』（经验结晶），推荐指数高。"),
 dict(cn="杰西卡", en="Jessica", jp="ジェシカ", cls=L, dun="王家地下道",
      relic="同上（同一遗物）", prob="25%",
      after="科里安多鲁村・民家", items=("—", "尤米尔的眼泪", "—"),
      skill="决之技槽增长提高（Heat Up）", resist="冰 +25%，其余 −5%",
      gm="—", conv="杰拉德", year="445 – 468",
      note="起手数值最低，但高等级后的成长非常优秀，属于养成型角色。"),
 dict(cn="罗兰德", en="Roland", jp="ローランド", cls=H, dun="王家地下道",
      relic="上一遗物再往前走约 2 个画面", prob="50%",
      after="维尔诺亚・民家", items=("50000 OTH", "—", "—"),
      skill="紫炎石增量（Spirit Control）", resist="雷 +20%，暗 −20%",
      gm="—", conv="卡农、亚伦", year="548 – 577",
      note="数值略优于克拉德，但回馈只有钱，通常让位给克拉德。"),
 dict(cn="克拉德", en="Kraad", jp="クラッド", cls=H, dun="王家地下道",
      relic="同上（同一遗物）", prob="50%",
      after="维尔诺亚・民家", items=("银之克拉德（剑 ATK130）", "—", "—"),
      skill="铁拳（Iron Fist）", resist="炎・冰 +20%，雷・土 −20%",
      gm="—", conv="琪尔克", year="630 – 662",
      note="解放回馈的『银之克拉德』能用很久，是早期最值得解放的对象之一；高等级时 HP 更多。"),
 dict(cn="塞蕾斯", en="Celes", jp="セレス", cls=L, dun="塞尔德贝鲁克山岳遗迹",
      relic="记录点房间里的墙壁（挥剑砍几次破墙）", prob="30%",
      after="港町佐鲁迪", items=("—", "—", "300000 OTH"),
      skill="肉体贯通（Body Passage）", resist="全部 +5%",
      gm="—", conv="菲蕾丝、基尔姆、阿多尼斯、埃伦、泽农", year="556 – 583",
      note="初始招式『刺魂』带即死判定，连Boss都可能秒杀；初始技能『肉体贯通』正常要到终盘才学得到。最强轻战士候选。"),
 dict(cn="缇莉丝", en="Tyrith / Tylith", jp="ティリス", cls=L, dun="塞尔德贝鲁克山岳遗迹",
      relic="同上（同一遗物）", prob="70%",
      after="港町佐鲁迪", items=("—", "无欠的护符", "—"),
      skill="逆境（Adversity）", resist="雷 −20%，其余 +5%",
      gm="—", conv="阿多尼斯", year="636 – 659",
      note="出现率最高的轻战士；自称塞蕾斯后裔、满口关西腔的搞笑担当。"),
 dict(cn="阿尔姆", en="Alm", jp="アルム", cls=M, dun="塞尔德贝鲁克山岳遗迹",
      relic="泉水左侧一个画面的楼梯下方、左侧入口旁", prob="50%",
      after="昏き妄执之馆", items=("50000 OTH", "—", "—"),
      skill="超载（Overload）", resist="雷 +20%，炎 −20%",
      gm="重力祝福（Gravity Blessing／雷）", conv="菲蕾丝、塞尔维亚、克莉丝蒂", year="563 – 601",
      note="少数在合理等级就能学到『混沌符文』的法师，初始落雷很适合堆连击数。"),
 dict(cn="沃尔塔", en="Woltar", jp="ウォルター", cls=M, dun="塞尔德贝鲁克山岳遗迹",
      relic="同上（同一遗物）", prob="50%",
      after="昏き妄执之馆", items=("无欠的护身符", "—", "—"),
      skill="植物杀手（Plant Killer）", resist="雷 +20%，炎 −20%",
      gm="恶毒之音（Maleficent Harm／土）", conv="莉莉亚、莉迪亚、纱绀", year="724 – 752",
      note="土系大魔法可作为第三段决之技连携；前中期回复能力相当靠得住。"),
 dict(cn="纱绀", en="Sha-kon", jp="紗紺", cls=A, dun="苍枯之森",
      relic="记录点前方画面左侧的百合花丛", prob="90%",
      after="基塞纳草原", items=("棱镜宝石", "—", "圣衣不列颠尼亚长袍"),
      skill="丧失感情（Lost Emotion）", resist="炎・雷 +20%，冰・土 −20%",
      gm="—", conv="沃尔塔、魔智、各种哥雷姆", year="627 – 650",
      note="与克莉丝蒂几乎没有差异，只是较早学到冰羽；海兰的机关师。"),
 dict(cn="克莉丝蒂", en="Chrystie", jp="クリスティ", cls=A, dun="苍枯之森",
      relic="同上（同一遗物）", prob="10%",
      after="基塞纳草原", items=("50000 OTH", "—", "—"),
      skill="魔法防护（Protect Magic）", resist="圣・暗 +10%",
      gm="—", conv="菲蕾丝、塞尔维亚、阿尔姆", year="583 – ",
      note="初始就带三连射与星屑，10% 的低出现率；跑了追诗人的帕尔蒂亚公主。"),
 dict(cn="莉莉亚", en="Lylia", jp="リリア", cls=A, dun="图尔根矿山",
      relic="记录点左一个画面、蜂群后方的岩棚上", prob="50%",
      after="克雷尔蒙费兰・民家", items=("—", "大地宝石", "—"),
      skill="体能调整（Vital Adjustment）", resist="圣 +20%，炎 −20%",
      gm="—", conv="沃尔塔、莉迪亚", year="730 – 752",
      note="魔法实用、操作简单，但 DEX 是全部弓手里最低的。"),
 dict(cn="米莉蒂亚", en="Millidia", jp="ミリティア", cls=A, dun="图尔根矿山",
      relic="同上（同一遗物）", prob="50%",
      after="克雷尔蒙费兰・民家", items=("50000 OTH", "—", "—"),
      skill="恶魔杀手（Demon Slayer）", resist="全部 −5%",
      gm="—", conv="索菲拉", year="773 – 802",
      note="魔法表几乎全排在 85 级之后（不是笔误），属于彻底的后成型角色。"),
 dict(cn="卡农", en="Khanon", jp="カノン", cls=M, dun="阿尔杜拉水上神殿",
      relic="地图东端（无选择）", prob="100%",
      after="斯卡维亚溪谷", items=("贵族灵药", "—", "—"),
      skill="孤立挣扎（Solitary Struggle）", resist="暗 +20%，土 −20%",
      gm="恶毒之音（Maleficent Harm／土）", conv="罗兰德、莉雪露、亚伦、弗劳迪尔、菲蕾丝、艾尔德", year="539 – 581",
      note="智力不算高，但HP在法师里算多的。全英灵公认生前最讨厌的人。"),
 dict(cn="菲蕾丝", en="Phyress", jp="フィレス", cls=A, dun="阿尔杜拉水上神殿",
      relic="水门机关左侧一个画面的高台（先打掉大型怪，再与漂浮的小怪交换位置）", prob="90%",
      after="港町佐鲁迪・教会", items=("金之卵", "—", "300000 OTH"),
      skill="虚招（Feint）", resist="炎 +20%",
      gm="—", conv="塞蕾斯、基尔姆、迪恩、克莉丝蒂、塞尔维亚、卡农、阿尔姆", year="564 – 622",
      note="『虚招』以 ATK+MAG 计算伤害，凭高INT输出极高，配合回馈『金之卵』是弓手最强候选。"),
 dict(cn="艾尔德", en="Ehrde", jp="エルド", cls=A, dun="阿尔杜拉水上神殿",
      relic="同上（同一遗物）", prob="10%",
      after="港町佐鲁迪・教会", items=("—", "—", "—"),
      skill="魔术师杀手（Magic Slayer）", resist="土 +20%、暗 +20%，冰 −20%",
      gm="—", conv="卡农、法兰特、泽农、埃伦", year="555 – 581",
      note="唯一的男性弓手英灵，后期魔法更好；但解放后不给任何东西。"),
 dict(cn="亚伦", en="Aaron", jp="アーロン", cls=H, dun="萨玛沙漠",
      relic="沙漠东侧出口旁", prob="30%",
      after="科里安多鲁村・旅店", items=("50000 OTH", "—", "—"),
      skill="强力打击（Mighty Blow）", resist="冰 +20%，雷 −20%",
      gm="—", conv="罗兰德、弗劳迪尔、卡农", year="553 – 581",
      note="数值与招式都很中庸，没有突出优点。"),
 dict(cn="迪恩", en="Dyn", jp="ディーン", cls=H, dun="萨玛沙漠",
      relic="同上（同一遗物）", prob="50%",
      after="科里安多鲁村・旅店", items=("—", "大地宝石", "—"),
      skill="再生治疗（Regeneration Heal）", resist="炎・圣・暗 +20%，冰・土 −20%",
      gm="—", conv="希尔菲德、基尔姆、菲蕾丝", year="582 – ",
      note="抗性配置好、造型像武士；与赞德数值相当，看个人喜好。"),
 dict(cn="赞德", en="Zunde", jp="ザンデ", cls=H, dun="萨玛沙漠",
      relic="同上（同一遗物）", prob="20%",
      after="科里安多鲁村・旅店", items=("—", "—", "战乙女吊坠"),
      skill="巨人杀手（Giant Killer）", resist="圣 +20%，炎 −20%",
      gm="—", conv="法尔克斯", year="754 – 776",
      note="20% 的稀有度，台词搞笑梗最多；解放回馈『战乙女吊坠』。"),
 dict(cn="阿尔卡纳", en="Arcana", jp="アルカナ", cls=A, dun="苏鲁特火山洞窟",
      relic="无保护（封印石）区域", prob="50%",
      after="卡尔斯塔德・民家", items=("—", "50000 OTH", "—"),
      skill="英雄主义（Heroism）", resist="冰 +20%，雷 −20%",
      gm="—", conv="拉希卡", year="705 – 724",
      note="『英雄主义』（同伴阵亡时攻击力+20%）清小怪很强。"),
 dict(cn="索菲拉", en="Sophalla", jp="ソファラ", cls=A, dun="苏鲁特火山洞窟",
      relic="同上（同一遗物）", prob="50%",
      after="卡尔斯塔德・民家", items=("—", "—", "—"),
      skill="状态回复（Cure Condition）", resist="土 +20%，暗 −20%",
      gm="—", conv="米莉蒂亚", year="772 – 796",
      note="实力与阿尔卡纳相当，可惜解放后完全没有回馈。"),
 dict(cn="普索隆", en="Psoron", jp="ソロン", cls=M, dun="苏鲁特火山洞窟",
      relic="地图最右端、记录点前约 2 个画面", prob="40%",
      after="图尔根矿山", items=("—", "超驱动", "—"),
      skill="心灵爆发（Mind Burst）", resist="圣・暗 −20%，其余 +10%",
      gm="大地苏醒（Animate Earth／炎）", conv="—", year="423 – 450",
      note="防御强化与燃烧风暴的发明者；招式像米特拉，大魔法偏弱。"),
 dict(cn="法兰特", en="Farant", jp="ファーラント", cls=M, dun="苏鲁特火山洞窟",
      relic="同上（同一遗物）", prob="60%",
      after="图尔根矿山", items=("超驱动", "—", "—"),
      skill="魔法抵抗（Resist Magic）", resist="圣 +20%，暗 −20%",
      gm="重力祝福（Gravity Blessing／雷）", conv="克雷森特、艾尔德", year="554 – 581",
      note="整体数值优于普索隆，与罗塞塔阵营同队时有大量吐槽对话。"),
 dict(cn="塞尔维亚", en="Seluvia", jp="セルヴィア", cls=M, dun="昏き妄执之馆",
      relic="左侧尽头小房间、最上层台座（无选择）", prob="100%",
      after="阿尔杜拉水上神殿", items=("—", "—", "炼金术之书"),
      skill="弑神者（God Slayer）", resist="全部 0",
      gm="重力祝福（Gravity Blessing／雷）", conv="克莉丝蒂、菲蕾丝、阿尔姆、迪恩", year="573 – ",
      note="初始技能『弑神者』在游戏后半非常好用；诗人，与克莉丝蒂是官配气氛。"),
 dict(cn="阿多尼斯", en="Adonis", jp="アドニス", cls=H, dun="克劳萨斯森林遗迹",
      relic="记录点左侧数个画面（跳过废墟）", prob="60%",
      after="维尔诺亚・民家", items=("重战士知识", "—", "—"),
      skill="观察（Observation）", resist="圣 −30%，其余 +10%",
      gm="—", conv="塞蕾斯、克雷森特、埃伦、泽农、琪尔克、缇莉丝", year="553 – 581",
      note="数值优于法尔克斯，『观察』在Boss持久战中非常强。"),
 dict(cn="法尔克斯", en="Falx", jp="ファルクス", cls=H, dun="克劳萨斯森林遗迹",
      relic="同上（同一遗物）", prob="40%",
      after="维尔诺亚・民家", items=("—", "—", "识者的经验"),
      skill="幽灵克星（Ghostbuster）", resist="暗 +20%，冰 −20%",
      gm="—", conv="阿琉泽（剧透人物）、赞德", year="350 – 375",
      note="想单挑布拉姆斯结果失败的冒险者；选他的理由不多，胜在回馈是经验结晶。"),
 dict(cn="弗劳迪尔", en="Fraudir", jp="フローディア", cls=L, dun="克劳萨斯森林遗迹",
      relic="地图左侧狂暴巨魔（Wild Trolls）后方", prob="40%",
      after="卡尔斯塔德・民家", items=("—", "50000 OTH", "—"),
      skill="防御动作（Guard Motion）", resist="暗 +20%，炎 −20%",
      gm="—", conv="莉雪露、亚伦、卡农", year="556 – 581",
      note="多段连击招式最多，堆连击数与紫炎石很顺手。"),
 dict(cn="琪尔克", en="Circe", jp="キルケ", cls=L, dun="克劳萨斯森林遗迹",
      relic="同上（同一遗物）", prob="40%",
      after="卡尔斯塔德・民家", items=("克拉德之铠", "—", "—"),
      skill="硬体（Hard Body）", resist="雷 −20%，其余 +5%",
      gm="—", conv="克拉德、阿多尼斯", year="634 – 658",
      note="初始自带一身好装备，回馈『克拉德之铠』是稀有防具——与克拉德并列为最值得解放的角色。"),
 dict(cn="拉希卡", en="Rasheeka", jp="ラシーカ", cls=L, dun="克劳萨斯森林遗迹",
      relic="同上（同一遗物）", prob="20%",
      after="卡尔斯塔德・民家", items=("贤者灵药", "—", "—"),
      skill="飞道具防护（Missile Protection）", resist="圣・暗 −10%，其余 +5%",
      gm="—", conv="阿尔卡纳", year="704 – 724",
      note="全能型，攻守均衡；20% 的低出现率。"),
 dict(cn="莉迪亚", en="Lydia", jp="リディア", cls=A, dun="龙之墓场",
      relic="出口附近洞底", prob="50%",
      after="克雷尔蒙费兰・民家", items=("—", "—", "—"),
      skill="真实视界（True Seeing）", resist="冰 +20%，雷 −20%",
      gm="—", conv="莉莉亚、沃尔塔", year="748 – 769",
      note="弓手里数值相对较高，可惜解放后什么都不给。"),
 dict(cn="阿特蕾西娅", en="Atracia / Atrasia", jp="アトレイシア", cls=A, dun="龙之墓场",
      relic="同上（同一遗物）", prob="50%",
      after="克雷尔蒙费兰・民家", items=("—", "—", "大地宝石"),
      skill="野兽杀手（Beast Slayer）", resist="土 +20%，暗 −20%",
      gm="—", conv="—", year="308 – 333",
      note="广范围、好按的招式一整套，操作手感最好；无战斗对话。"),
 dict(cn="泽农", en="Xehnon", jp="ゼノン", cls=M, dun="奉龙殿",
      relic="触碰盾像后被传送的毒房间、右上台座", prob="90%",
      after="萨玛沙漠", items=("—", "—", "—"),
      skill="魔法控制（Magic Control）", resist="炎 +20%，圣 −20%",
      gm="大地苏醒（Animate Earth／炎）", conv="埃伦、克雷森特、艾尔德、阿多尼斯、塞蕾斯、菲蕾丝", year="562 – 586",
      note="唯一能学全所有魔法的法师、INT 全场最高，代价是HP很低。"),
 dict(cn="魔智", en="Masato", jp="魔智", cls=M, dun="奉龙殿",
      relic="同上（同一遗物）", prob="10%",
      after="萨玛沙漠", items=("至上级灵药", "—", "—"),
      skill="昆虫杀手（Insect Slayer）", resist="土 +20%，暗 −20%",
      gm="恶毒之音（Maleficent Harm／土）", conv="纱绀", year="658 – 681",
      note="初始魔法就很齐，大魔法也比泽农好用；10% 稀有。"),
 dict(cn="埃伦", en="Ehlen", jp="エーレン", cls=H, dun="奉龙殿",
      relic="记录点最左侧、放入符文石开启的门后（Corona 区）", prob="30%",
      after="苍枯之森", items=("50000 OTH", "—", "—"),
      skill="双重刃（Double Edge）", resist="全部 +5%",
      gm="—", conv="克雷森特、塞蕾斯、阿多尼斯、艾尔德、泽农", year="549 – 581",
      note="招式组合（下劈→突进→大范围）非常实用，是最顺手的重战士之一。"),
 dict(cn="基尔姆", en="Guilm", jp="ギルム", cls=H, dun="奉龙殿",
      relic="同上（同一遗物）", prob="50%",
      after="苍枯之森", items=("—", "棱镜宝石", "—"),
      skill="坚韧（Toughness）＋急救（First Aid）", resist="炎・土 −20%，其余 +10%",
      gm="—", conv="希尔菲德、迪恩、菲蕾丝、塞蕾斯、阿莉夏", year="546 – 581",
      note="CON / HP 全角色顶级，双初始技能都很实用；塞蕾斯的副官。"),
 dict(cn="杰拉德", en="Gerald", jp="ジェラルド", cls=H, dun="奉龙殿",
      relic="同上（同一遗物）", prob="20%",
      after="苍枯之森", items=("50000 OTH", "—", "女神灵药"),
      skill="屠龙（Dragon Slayer）", resist="土 +25%，其余 −5%",
      gm="—", conv="杰西卡", year="464 – 489",
      note="初始技能『屠龙』正好在拿到他的时期特别好用；20% 稀有。"),
 dict(cn="克雷森特", en="Crescent", jp="クレセント", cls=L, dun="奉龙殿",
      relic="奉龙殿 Eclipse／Corona 区高处台座（用棉帽符文石飘落）", prob="60%",
      after="精灵之森", items=("—", "贵族灵药", "10 OTH"),
      skill="毅力（Guts）", resist="炎 +20%，土 −20%",
      gm="—", conv="埃伦、泽农、阿多尼斯、法兰特", year="562 – ",
      note="平均数值高于露茵，但招式学得较晚；罗塞塔白辉将军，缠着埃伦不放。"),
 dict(cn="露茵", en="Lwyn / Ruin", jp="ルイン", cls=L, dun="奉龙殿",
      relic="同上（同一遗物）", prob="40%",
      after="精灵之森", items=("—", "女神灵药", "—"),
      skill="不净杀手（Unholy Slayer）", resist="土 +20%，圣 −20%",
      gm="—", conv="—", year="324 – 346",
      note="全部招式都比克雷森特学得早，前期更好用；无战斗对话。"),
 dict(cn="伊吉斯", en="Aegis", jp="イージス", cls=M, dun="斯卡维亚溪谷",
      relic="出口附近（无选择）", prob="100%",
      after="港町佐鲁迪・民家", items=("—", "炼金术之书", "—"),
      skill="鳞甲粉碎（Scale Slasher）", resist="暗 +20%，冰 −20%",
      gm="潮汐（Tidal Wave／冰）", conv="—", year="390 – 418",
      note="「没有尖帽的米特拉」：土水系大魔法＋必得；海中战死的名将。"),
]

# ---------------- 生成 HTML ----------------
E = html.escape
CLS_COLOR = {L: "#8fd0ff", H: "#ff9f7a", A: "#a9e08a", M: "#d5a8ff"}
CLS_ORDER = [L, H, A, M]

def stat_counts():
    c = {}
    for d in D:
        c[d["cls"]] = c.get(d["cls"], 0) + 1
    return c

def table_rows():
    out = []
    for i, d in enumerate(D, 1):
        col = CLS_COLOR[d["cls"]]
        out.append(f"""      <tr data-cls="{d['cls']}">
        <td class="num">{i}</td>
        <td class="nm"><b>{E(d['cn'])}</b><span class="jp">{E(d['en'])}／{E(d['jp'])}</span></td>
        <td><span class="tag" style="--c:{col}">{d['cls']}</span></td>
        <td>{E(d['dun'])}</td>
        <td class="prob">{d['prob']}</td>
        <td>{E(d['year'])}</td>
        <td>{E(d['skill'])}</td>
        <td>{E(d['items'][0]) if d['items'][0] != '—' else '—'}</td>
      </tr>""")
    return "\n".join(out)

# 按迷宫分组
groups, seen = [], []
for d in D:
    if d["dun"] not in seen:
        seen.append(d["dun"]); groups.append((d["dun"], []))
for d in D:
    for name, lst in groups:
        if name == d["dun"]:
            lst.append(d)

def cards():
    out = []
    for dun, lst in groups:
        first = lst[0]
        out.append(f"""  <section class="dun">
    <h3><span class="dot"></span>{E(dun)}<em>遗物 {sum(1 for x in lst if not x['relic'].startswith('同上'))} 处／英灵 {len(lst)} 名</em></h3>""")
        cur_relic = None
        for d in lst:
            if d["relic"] != cur_relic:
                cur_relic = d["relic"]
                out.append(f'    <p class="relic">◈ 遗物位置：{E(d["relic"])}</p>')
            col = CLS_COLOR[d["cls"]]
            a, b, c = (E(x) if x != "—" else '<span class="none">—</span>' for x in d["items"])
            out.append(f"""    <article class="card" style="--c:{col}">
      <header>
        <h4>{E(d['cn'])}</h4>
        <p class="alias">{E(d['en'])}／{E(d['jp'])}<span class="pill">{d['cls']}</span><span class="pill prob">出现率 {d['prob']}</span></p>
      </header>
      <dl>
        <div><dt>生卒年（大陆历）</dt><dd>{E(d['year'])}</dd></div>
        <div><dt>初始技能</dt><dd>{E(d['skill'])}</dd></div>
        <div><dt>属性抗性</dt><dd>{E(d['resist'])}</dd></div>
        <div><dt>大魔法</dt><dd>{E(d['gm'])}</dd></div>
        <div><dt>解放后所在</dt><dd>{E(d['after'])}</dd></div>
        <div><dt>战斗对话对象</dt><dd>{E(d['conv'])}</dd></div>
        <div class="wide"><dt>解放回馈（第4章前／第5章后／红莲迷宫开放后）</dt><dd>{a}　|　{b}　|　{c}</dd></div>
      </dl>
      <p class="note">{E(d['note'])}</p>
    </article>""")
        out.append("  </section>")
    return "\n".join(out)

# ============ 战斗技能对照数据 ============
# 招式：(英文名, 中文名, AP, 段数, 判定范围, 特殊效果)
SW_MOVES = [
 ("Sunset Ruster","落日突刺",6,"9×1","中／高","—"),
 ("Double Wind","双风斩",8,"4×2","中","—"),
 ("Ray Up Sword","上射剑",8,"2×4","中","浮空"),
 ("Ray Down Sword","下射剑",7,"2×4","中／低","倒地"),
 ("Assault Step","突袭步",5,"3×2","低","—"),
 ("Tri Crusade","三连圣战",8,"3×3","中／高","浮空（强制倒地）"),
 ("Over Spin","回转踢",6,"13×1","中","浮空、气绝10%"),
 ("Surprise Throw","投掷匕首",6,"6×2","低","破防"),
 ("Energy Steal","能量吸取",8,"6×2","低","吸收HP"),
 ("Shadow Snap","影缝",7,"5×2","低","—"),
 ("Soul Piercing","刺魂",8,"8×1","中","即死10%"),
 ("Misty Phantom","雾幻",9,"2×4","中","—"),
 ("Resonate Pain","共鸣痛击",9,"2×4","中","—"),
 ("Holy Smite","圣光斩",9,"5×2","中","圣属性80%"),
 ("Magic Lock","魔法封锁",7,"5×2","中","沉默30%"),
 ("Second Ruin","第二破灭",9,"2×6","低／中／高","浮空（红莲迷宫取得）"),
]
SW_CHARS = [
 ("莉雪露","Richelle",{"Sunset Ruster":0,"Double Wind":0,"Ray Up Sword":0,"Assault Step":6,"Tri Crusade":14,"Magic Lock":23,"Over Spin":31,"Holy Smite":40,"Resonate Pain":48}),
 ("希尔菲德","Sylphide",{"Sunset Ruster":0,"Assault Step":0,"Double Wind":0,"Surprise Throw":9,"Tri Crusade":17,"Magic Lock":26,"Holy Smite":34,"Ray Down Sword":43,"Resonate Pain":51}),
 ("杰西卡","Jessica",{"Sunset Ruster":0,"Assault Step":0,"Surprise Throw":0,"Double Wind":7,"Ray Up Sword":16,"Resonate Pain":25,"Tri Crusade":35,"Energy Steal":43,"Misty Phantom":52}),
 ("塞蕾斯","Celes",{"Soul Piercing":0,"Misty Phantom":0,"Ray Down Sword":0,"Ray Up Sword":7,"Surprise Throw":15,"Over Spin":23,"Double Wind":30,"Assault Step":38,"Energy Steal":45}),
 ("缇莉丝","Tyrith",{"Sunset Ruster":0,"Ray Up Sword":0,"Assault Step":0,"Surprise Throw":8,"Over Spin":16,"Soul Piercing":24,"Tri Crusade":32,"Double Wind":40,"Holy Smite":48}),
 ("弗劳迪尔","Fraudir",{"Sunset Ruster":0,"Ray Up Sword":0,"Resonate Pain":0,"Tri Crusade":8,"Misty Phantom":16,"Shadow Snap":24,"Double Wind":32,"Over Spin":40,"Holy Smite":48}),
 ("琪尔克","Circe",{"Energy Steal":0,"Sunset Ruster":0,"Double Wind":0,"Assault Step":8,"Tri Crusade":16,"Ray Down Sword":24,"Over Spin":32,"Soul Piercing":40,"Holy Smite":48}),
 ("拉希卡","Rasheeka",{"Assault Step":0,"Over Spin":0,"Ray Up Sword":0,"Double Wind":8,"Shadow Snap":16,"Tri Crusade":24,"Energy Steal":32,"Misty Phantom":40,"Resonate Pain":48}),
 ("克雷森特","Crescent",{"Over Spin":0,"Shadow Snap":0,"Magic Lock":0,"Assault Step":7,"Ray Down Sword":14,"Ray Up Sword":22,"Tri Crusade":30,"Soul Piercing":38,"Misty Phantom":46}),
 ("露茵","Lwyn",{"Assault Step":0,"Over Spin":0,"Ray Down Sword":0,"Surprise Throw":7,"Tri Crusade":12,"Shadow Snap":17,"Misty Phantom":22,"Energy Steal":30,"Soul Piercing":38}),
]
GS_MOVES = [
 ("Sideswing Cut","横斩",7,"12×1","中","击退（可蓄力）"),
 ("Buster Swing","破坏挥击",8,"14×1","中／高","—"),
 ("Dreaded Radius","恐惧半径",9,"16×1","高","—"),
 ("Bloody Cascade","血之瀑布",13,"4×2","低／中／高","浮空"),
 ("Sweep Dive","俯冲扫击",7,"15×1","中／高","破防"),
 ("Structure Shoot","结构射击",8,"11×1","低／中／高","浮空"),
 ("Remove Hard","破硬",7,"9×1","低／中／高","—"),
 ("Lower Split","下劈",8,"5×2","低／中／高","—"),
 ("Quick Stab","快速突刺",7,"15×1","中","—"),
 ("Current Spine","电流脊",8,"3×3","中","判定时间长"),
 ("Over Left","左勾拳",6,"14×1","中","气绝10%、击退（可蓄力）"),
 ("Blast Kick","爆踢",7,"12×1","中","击退"),
 ("Armed Break","武装破坏",7,"9×1","中","—"),
 ("Iron Bash","铁击",6,"12×1","中","浮空、击退（可蓄力）"),
 ("Forbid Noise","禁声",7,"9×1","中","沉默30%"),
 ("Sonic Edge","音速刃",10,"7×2","中","击退（红莲迷宫取得）"),
]
GS_CHARS = [
 ("罗兰德","Roland",{"Sideswing Cut":0,"Structure Shoot":0,"Buster Swing":0,"Blast Kick":8,"Over Left":16,"Dreaded Radius":24,"Bloody Cascade":32,"Forbid Noise":40,"Current Spine":48}),
 ("克拉德","Kraad",{"Sideswing Cut":0,"Sweep Dive":0,"Over Left":0,"Iron Bash":8,"Quick Stab":16,"Dreaded Radius":24,"Remove Hard":32,"Blast Kick":40,"Bloody Cascade":48}),
 ("亚伦","Aaron",{"Sideswing Cut":0,"Structure Shoot":0,"Quick Stab":0,"Buster Swing":6,"Sweep Dive":14,"Iron Bash":23,"Dreaded Radius":31,"Blast Kick":40,"Bloody Cascade":48}),
 ("迪恩","Dyn",{"Quick Stab":0,"Lower Split":0,"Bloody Cascade":0,"Armed Break":6,"Iron Bash":14,"Buster Swing":23,"Sweep Dive":31,"Current Spine":40,"Dreaded Radius":48}),
 ("赞德","Zunde",{"Sweep Dive":0,"Over Left":0,"Dreaded Radius":0,"Blast Kick":3,"Sideswing Cut":14,"Quick Stab":23,"Buster Swing":31,"Structure Shoot":40,"Bloody Cascade":48}),
 ("阿多尼斯","Adonis",{"Armed Break":0,"Iron Bash":0,"Remove Hard":0,"Quick Stab":7,"Over Left":15,"Sweep Dive":23,"Bloody Cascade":40,"Dreaded Radius":48}),
 ("法尔克斯","Falx",{"Sideswing Cut":0,"Lower Split":0,"Buster Swing":0,"Quick Stab":7,"Over Left":15,"Forbid Noise":23,"Dreaded Radius":32,"Bloody Cascade":40,"Current Spine":48}),
 ("埃伦","Ehlen",{"Buster Swing":0,"Structure Shoot":0,"Dreaded Radius":0,"Sideswing Cut":8,"Forbid Noise":16,"Blast Kick":24,"Current Spine":32,"Bloody Cascade":40,"Sweep Dive":48}),
 ("基尔姆","Guilm",{"Over Left":0,"Dreaded Radius":0,"Remove Hard":0,"Iron Bash":9,"Armed Break":17,"Buster Swing":26,"Blast Kick":34,"Quick Stab":42,"Sweep Dive":50}),
 ("杰拉德","Gerald",{"Quick Stab":0,"Lower Split":0,"Armed Break":0,"Buster Swing":8,"Iron Bash":16,"Sweep Dive":24,"Dreaded Radius":32,"Over Left":40,"Bloody Cascade":48}),
]
BW_MOVES = [
 ("Single Shot","单发射击",4,"7×1","可变","—"),
 ("Dual Task","双重射击",6,"6×2","可变","—"),
 ("3-Way","三向射击",6,"5×3","可变","—"),
 ("Stardust","星屑",7,"3×4","可变","弓手主力，范围极广"),
 ("Wave Motion","波动",7,"9×2","固定・中","—"),
 ("Aiming Wisp","瞄准灵光",7,"4×3","追踪・中","圣属性20%"),
 ("Rising Wisp","升腾灵光",8,"7×2","追踪・低","浮空、圣属性40%"),
 ("Throat Shoot","喉部射击",6,"10×1","可变","沉默30%"),
 ("Poison Shoot","剧毒射击",6,"9×1","可变","毒30%、土属性80%"),
 ("Weathering Order","风化命令",7,"9×1","可变","石化30%"),
 ("Flare Shoot","闪光射击",9,"10×1","可变","炎属性80%"),
 ("Flame Shoot","烈焰射击",9,"16×1","可变","浮空、炎属性150%（伤害倍率最高）"),
 ("Flake Flap","冰羽散弹",9,"3×8","可变・扇形","炎属性20%"),
 ("Restrict Distortion","扭曲封锁",8,"3×n","固定","麻痹"),
 ("Buster Shoot","破坏射击",9,"18×1","可变","气绝10%（红莲迷宫取得）"),
]
BW_CHARS = [
 ("纱绀","Sha-kon",{"Dual Task":0,"Poison Shoot":0,"Restrict Distortion":0,"Flare Shoot":8,"Aiming Wisp":17,"Flake Flap":24,"Weathering Order":31,"Flame Shoot":39,"Wave Motion":46}),
 ("克莉丝蒂","Chrystie",{"Single Shot":0,"Dual Task":0,"3-Way":0,"Stardust":8,"Throat Shoot":16,"Wave Motion":24,"Flame Shoot":32,"Rising Wisp":40,"Restrict Distortion":48}),
 ("莉莉亚","Lylia",{"Single Shot":0,"Aiming Wisp":0,"Rising Wisp":0,"Dual Task":8,"Flare Shoot":17,"Stardust":25,"Throat Shoot":33,"Wave Motion":42,"Restrict Distortion":50}),
 ("米莉蒂亚","Millidia",{"Single Shot":0,"Dual Task":0,"Poison Shoot":0,"Weathering Order":9,"Throat Shoot":17,"Flare Shoot":26,"Flake Flap":35,"Stardust":43,"Flame Shoot":52}),
 ("菲蕾丝","Phyress",{"Flare Shoot":0,"Flame Shoot":0,"Flake Flap":0,"Poison Shoot":7,"Weathering Order":15,"Throat Shoot":22,"Restrict Distortion":30,"Stardust":37,"Aiming Wisp":45}),
 ("艾尔德","Ehrde",{"Dual Task":0,"Poison Shoot":0,"Flame Shoot":0,"Single Shot":8,"Throat Shoot":16,"Restrict Distortion":24,"Weathering Order":32,"Stardust":40,"Rising Wisp":48}),
 ("阿尔卡纳","Arcana",{"Weathering Order":0,"Stardust":0,"Wave Motion":0,"3-Way":7,"Flare Shoot":16,"Flake Flap":24,"Throat Shoot":32,"Aiming Wisp":40,"Restrict Distortion":48}),
 ("索菲拉","Sophalla",{"3-Way":0,"Dual Task":0,"Poison Shoot":0,"Weathering Order":8,"Wave Motion":16,"Throat Shoot":24,"Restrict Distortion":32,"Aiming Wisp":40,"Stardust":48}),
 ("莉迪亚","Lydia",{"Dual Task":0,"Weathering Order":0,"Stardust":0,"Wave Motion":8,"Throat Shoot":16,"Flake Flap":23,"Rising Wisp":31,"Restrict Distortion":38,"Flame Shoot":46}),
 ("阿特蕾西娅","Atracia",{"Dual Task":0,"Flare Shoot":0,"Flake Flap":0,"Weathering Order":8,"3-Way":16,"Flame Shoot":24,"Stardust":32,"Rising Wisp":40,"Restrict Distortion":48}),
]
MG_MOVES = [
 ("Cool Damsel","冷艳少女",16,"3段（8・7・9）","冻结"),
 ("Lightning Bolt","落雷",17,"4×6","麻痹"),
 ("Burn Storm","燃烧风暴",18,"25×1","浮空"),
 ("Poison Blow","剧毒吹息",17,"28×1","毒"),
 ("Prismic Missile","棱镜飞弹",21,"5×7","全异常状态"),
 ("Dark Saber","暗黑剑",21,"3段（9・6・14）","—"),
]
MG_CHARS = [
 ("米特拉","Mithra",{"Cool Damsel":0,"Lightning Bolt":8,"Burn Storm":16,"Poison Blow":28,"Prismic Missile":43,"Dark Saber":55}),
 ("阿尔姆","Alm",{"Lightning Bolt":0,"Cool Damsel":8,"Poison Blow":16,"Burn Storm":28,"Dark Saber":43,"Prismic Missile":45}),
 ("沃尔塔","Woltar",{"Poison Blow":0,"Burn Storm":8,"Lightning Bolt":16,"Cool Damsel":28,"Prismic Missile":45,"Dark Saber":48}),
 ("卡农","Khanon",{"Poison Blow":0,"Burn Storm":8,"Lightning Bolt":16,"Cool Damsel":28,"Dark Saber":45,"Prismic Missile":55}),
 ("普索隆","Psoron",{"Burn Storm":0,"Poison Blow":8,"Lightning Bolt":16,"Cool Damsel":28,"Dark Saber":45,"Prismic Missile":55}),
 ("法兰特","Farant",{"Lightning Bolt":0,"Cool Damsel":8,"Burn Storm":16,"Poison Blow":28,"Prismic Missile":45,"Dark Saber":48}),
 ("塞尔维亚","Seluvia",{"Lightning Bolt":0,"Burn Storm":8,"Cool Damsel":16,"Poison Blow":28,"Prismic Missile":45,"Dark Saber":55}),
 ("泽农","Xehnon",{"Burn Storm":0,"Poison Blow":6,"Lightning Bolt":15,"Cool Damsel":27,"Dark Saber":42,"Prismic Missile":54}),
 ("魔智","Masato",{"Poison Blow":0,"Burn Storm":8,"Lightning Bolt":16,"Cool Damsel":28,"Dark Saber":45,"Prismic Missile":48}),
 ("伊吉斯","Aegis",{"Cool Damsel":0,"Poison Blow":8,"Lightning Bolt":16,"Burn Storm":28,"Prismic Missile":45,"Dark Saber":48}),
]
# 法师菜单魔法（辅助・回复系）
MENU_SPELLS = [
 ("Might Reinforce","攻击强化"),
 ("Guard Reinforce","防御强化"),
 ("Spell Reinforce","魔法威力强化"),
 ("Reduce Power","攻击弱化"),
 ("Reduce Guard","防御弱化"),
 ("Prevent Sorcery","魔法妨害"),
 ("Reflect Sorcery","魔法反射"),
 ("Cure Plums","HP回复"),
 ("Evoke Feather","战斗不能回复"),
 ("Glacial Blizzard","冰属性攻击"),
 ("Thunderstorm","雷属性攻击"),
 ("Explosion","炎属性攻击"),
 ("Earth Grave","土属性攻击"),
 ("Ordinary Shape","特殊系"),
 ("Astral Maze","特殊系"),
 ("Spiritual Thorn","特殊系"),
 ("Chaotic Rune","特殊系"),
]
MENU_CHARS = [
 ("米特拉","Mithra",{"Ordinary Shape":5,"Glacial Blizzard":10,"Might Reinforce":12,"Thunderstorm":18,"Cure Plums":20,"Reduce Power":22,"Guard Reinforce":25,"Evoke Feather":30,"Spell Reinforce":32,"Explosion":34,"Prevent Sorcery":36,"Reduce Guard":38,"Earth Grave":41,"Astral Maze":45,"Spiritual Thorn":48,"Reflect Sorcery":51}),
 ("阿尔姆","Alm",{"Reduce Power":0,"Thunderstorm":10,"Reduce Guard":12,"Explosion":18,"Guard Reinforce":20,"Spell Reinforce":22,"Might Reinforce":25,"Ordinary Shape":30,"Cure Plums":32,"Earth Grave":34,"Prevent Sorcery":36,"Chaotic Rune":38,"Glacial Blizzard":41,"Spiritual Thorn":48,"Reflect Sorcery":51,"Astral Maze":55}),
 ("沃尔塔","Woltar",{"Ordinary Shape":5,"Earth Grave":10,"Cure Plums":12,"Thunderstorm":18,"Spell Reinforce":20,"Guard Reinforce":22,"Might Reinforce":25,"Evoke Feather":30,"Reduce Power":32,"Explosion":34,"Prevent Sorcery":36,"Reduce Guard":38,"Glacial Blizzard":41,"Astral Maze":43,"Reflect Sorcery":51,"Spiritual Thorn":55}),
 ("卡农","Khanon",{"Guard Reinforce":5,"Earth Grave":10,"Reduce Power":12,"Explosion":18,"Cure Plums":20,"Spell Reinforce":22,"Reduce Guard":25,"Might Reinforce":30,"Ordinary Shape":32,"Glacial Blizzard":34,"Prevent Sorcery":36,"Chaotic Rune":38,"Thunderstorm":41,"Spiritual Thorn":43,"Astral Maze":48,"Reflect Sorcery":51}),
 ("普索隆","Psoron",{"Guard Reinforce":0,"Explosion":10,"Reduce Guard":12,"Earth Grave":18,"Reduce Power":20,"Might Reinforce":22,"Cure Plums":25,"Ordinary Shape":30,"Spell Reinforce":32,"Thunderstorm":34,"Evoke Feather":38,"Prevent Sorcery":40,"Glacial Blizzard":41,"Astral Maze":43,"Spiritual Thorn":48,"Reflect Sorcery":55}),
 ("法兰特","Farant",{"Ordinary Shape":5,"Explosion":10,"Guard Reinforce":12,"Glacial Blizzard":18,"Cure Plums":20,"Reduce Power":22,"Reduce Guard":25,"Might Reinforce":30,"Spell Reinforce":32,"Earth Grave":34,"Prevent Sorcery":36,"Evoke Feather":38,"Thunderstorm":41,"Astral Maze":43,"Reflect Sorcery":51,"Spiritual Thorn":55}),
 ("塞尔维亚","Seluvia",{"Ordinary Shape":5,"Explosion":10,"Cure Plums":12,"Thunderstorm":18,"Guard Reinforce":20,"Evoke Feather":22,"Reduce Power":25,"Might Reinforce":30,"Spell Reinforce":32,"Glacial Blizzard":34,"Prevent Sorcery":36,"Reduce Guard":38,"Earth Grave":41,"Astral Maze":43,"Spiritual Thorn":48,"Reflect Sorcery":51}),
 ("泽农","Xehnon",{"Cure Plums":5,"Explosion":9,"Ordinary Shape":12,"Earth Grave":17,"Guard Reinforce":20,"Might Reinforce":22,"Spell Reinforce":25,"Evoke Feather":30,"Reduce Power":32,"Thunderstorm":33,"Prevent Sorcery":35,"Reduce Guard":38,"Glacial Blizzard":40,"Spiritual Thorn":44,"Astral Maze":47,"Reflect Sorcery":50,"Chaotic Rune":52}),
 ("魔智","Masato",{"Reduce Guard":5,"Earth Grave":10,"Reduce Power":12,"Glacial Blizzard":18,"Spell Reinforce":20,"Cure Plums":22,"Ordinary Shape":25,"Guard Reinforce":30,"Might Reinforce":32,"Explosion":34,"Prevent Sorcery":36,"Chaotic Rune":38,"Thunderstorm":41,"Spiritual Thorn":43,"Reflect Sorcery":51,"Astral Maze":55}),
 ("伊吉斯","Aegis",{"Ordinary Shape":5,"Thunderstorm":10,"Guard Reinforce":12,"Glacial Blizzard":18,"Cure Plums":20,"Reduce Power":22,"Reduce Guard":25,"Spell Reinforce":30,"Might Reinforce":32,"Explosion":34,"Prevent Sorcery":36,"Evoke Feather":38,"Earth Grave":41,"Astral Maze":43,"Reflect Sorcery":51,"Spiritual Thorn":55}),
]

import re as _re

def heat_total(spec):
    """把「9×1」「3段（8・7・9）」换算成合计热量；无法换算返回 —"""
    t = spec.replace("段", "").strip()
    if "（" in t:
        nums = _re.findall(r"\d+", t.split("（")[1])
        return sum(int(n) for n in nums) if nums else "—"
    if "×" in t:
        a, b = t.split("×")
        try:
            return int(a) * int(b)
        except ValueError:
            return "—"
    return "—"

def lv_cell(lv):
    if lv is None:
        return '<td class="none">·</td>'
    if lv == 0:
        return '<td class="ini">初</td>'
    return f'<td>{lv}</td>'

def prop_table(moves, chars, kind):
    """kind: sword / gs / bow / mg"""
    rows = []
    for m in moves:
        en, cn = m[0], m[1]
        if kind == "mg":
            ap, hits, sp = m[2], m[3], m[4]
        else:
            ap, hits, area, sp = m[2], m[3], m[4], m[5]
        learners = []
        for ccn, cen, d in chars:
            if en in d:
                lv = d[en]
                learners.append(f"{ccn}（{'初' if lv == 0 else lv}）")
        ht = heat_total(hits)
        if kind == "mg":
            cells = f"<td>{ap}</td><td>{hits}</td><td class='ht'>{ht}</td><td>{sp}</td>"
        else:
            cells = f"<td>{ap}</td><td>{hits}</td><td class='ht'>{ht}</td><td>{area}</td><td>{sp}</td>"
        rows.append(f"      <tr><td class='mv'><b>{E(cn)}</b><span>{E(en)}</span></td>{cells}<td class='who'>{E('、'.join(learners))}</td></tr>")
    if kind == "mg":
        head = "<th>招式</th><th>AP</th><th>热量×段数</th><th>合计热量</th><th>特殊效果</th><th>可习得者（习得等级）</th>"
    else:
        head = "<th>招式</th><th>AP</th><th>热量×段数</th><th>合计热量</th><th>判定范围</th><th>特殊效果</th><th>可习得者（习得等级）</th>"
    return f'<div class="tblwrap"><table class="mtx wide"><thead><tr>{head}</tr></thead><tbody>\n' + "\n".join(rows) + "\n</tbody></table></div>"

def matrix_table(moves, chars, first_head="招式（AP）"):
    mnames = [(m[0], m[1], m[2]) for m in moves]
    head = f"<th class='stick'>{first_head}</th>" + "".join(
        f"<th class='col'>{E(c[0])}</th>" for c in chars)
    rows = []
    for en, cn, ap in mnames:
        cells = "".join(lv_cell(d.get(en)) for _, _, d in chars)
        rows.append(f"      <tr><td class='stick mv'><b>{E(cn)}</b><span>{ap} AP</span></td>{cells}</tr>")
    return f'<div class="tblwrap"><table class="mtx"><thead><tr>{head}</tr></thead><tbody>\n' + "\n".join(rows) + "\n</tbody></table></div>"

def menu_matrix():
    head = "<th class='stick'>魔法</th>" + "".join(f"<th class='col'>{E(c[0])}</th>" for c in MENU_CHARS) + "<th>效果</th>"
    rows = []
    for en, eff in MENU_SPELLS:
        cells = "".join(lv_cell(d.get(en)) for _, _, d in MENU_CHARS)
        rows.append(f"      <tr><td class='stick mv'><b>{E(en)}</b></td>{cells}<td class='who'>{E(eff)}</td></tr>")
    return f'<div class="tblwrap"><table class="mtx"><thead><tr>{head}</tr></thead><tbody>\n' + "\n".join(rows) + "\n</tbody></table></div>"

skills_html = f"""
<h2>七、同职业技能对照<small>SKILL COMPENDIUM</small></h2>
<div class="rule"></div>
<div class="grid">
  <div class="box"><h5>✅ 完全共用的部分</h5><p>Soul Crush（轻：Whirling Ripper／重：Soul Evocation／弓：Pulverizing Storm）、红莲迷宫开箱的第 10 个通常攻击、以及靠符文装备习得的技能（Guts、Double Edge、屠龙、观察……）。<b>同一招式的动作、判定、伤害倍率在同职业间完全一致</b>，录像、手感可以照抄。</p></div>
  <div class="box"><h5>❌ 各自不同的部分</h5><p>①每人只学本职业招式库里的 <b>9 个</b>；②<b>习得等级</b>不同，起手三招也不同；③初始技能（Fixed Skill）为角色专属；④法师的菜单魔法列表与大魔法完全不同。</p></div>
  <div class="box"><h5>💡 差异怎么变成强度</h5><p>关键在于「起手招式」：起手便宜的破防（俯冲扫击／投掷匕首）、带浮空的（结构射击／三连圣战）、带即死的（刺魂）会直接改变连段思路。等级差只是早晚问题，<b>起手招式才决定角色上限</b>。</p></div>
</div>

<h3 class="sub">7-1　轻战士（剑）招式库</h3>
{prop_table(SW_MOVES, SW_CHARS, "sword")}
<p class="tip">要冲 Break 用<b>投掷匕首（破防）</b>；要堆段数用<b>回转踢／刺魂</b>；要收尾浮空用<b>三连圣战／上射剑</b>。</p>

<h3 class="sub">7-2　重战士（大剑）招式库</h3>
{prop_table(GS_MOVES, GS_CHARS, "gs")}
<p class="tip">重战士普遍「一段高伤」，<b>俯冲扫击是开局破防的最优解</b>；<b>结构射击</b>判定范围极大且能打到倒地敌人，是全能起手；<b>血之瀑布</b>AP 13 偏高，但打出炎之结晶后实际只花 5 点。</p>

<h3 class="sub">7-3　弓战士（弓）招式库</h3>
{prop_table(BW_MOVES, BW_CHARS, "bow")}
<p class="tip">弓手分「角度固定」（波动、扭曲封锁）与「自动瞄准」（星屑、单发射击等，好用得多）两类。<b>星屑</b>是弓手主力；<b>烈焰射击</b>伤害倍率最高（炎150%）；<b>瞄准／升腾灵光</b>带圣属性且能追踪，打无实体敌人特别省事。</p>

<h3 class="sub">7-4　魔术师攻击魔法</h3>
{prop_table(MG_MOVES, MG_CHARS, "mg")}
<p class="tip">6 种属性攻击魔法人人都会，差别只在谁更早学会。<b>落雷</b>段数最多、最适合堆连击；<b>剧毒吹息</b>不浮空、可稳定接后续；<b>棱镜飞弹</b>附加全部异常状态，是本作最实用的魔法之一。</p>

<h2>八、习得等级全矩阵<small>LEARN TABLE</small></h2>
<div class="rule"></div>
<p class="legend"><span class="lg ini-lg">初</span>＝加入时已习得　<span class="lg">数字</span>＝习得所需等级　<span class="lg none">·</span>＝该角色不会此招。<br>
用法：加入等级取决于队伍平均等级，所以<b>「初」越多、起手越强</b>的角色在早期就能立刻上场；数字偏后的招式在正常流程中往往练不到，可以视为「不存在」。</p>

<h3 class="sub">8-1　轻战士</h3>
{matrix_table(SW_MOVES, SW_CHARS)}
<h3 class="sub">8-2　重战士</h3>
{matrix_table(GS_MOVES, GS_CHARS)}
<h3 class="sub">8-3　弓战士</h3>
{matrix_table(BW_MOVES, BW_CHARS)}
<h3 class="sub">8-4　魔术师（攻击魔法）</h3>
{matrix_table(MG_MOVES, MG_CHARS)}
<p class="tip">注：阿多尼斯在原资料中第 9 招重复记为『铁击』，此表按 8 招收录。</p>

<h2>九、魔术师菜单魔法对照<small>MAGE SPELLS</small></h2>
<div class="rule"></div>
<p class="legend">这张表决定「谁的奶量／辅助更早到位」，是选法师的主要依据。所有法师最终都能学满大部分魔法，差别在<b>时间点</b>。</p>
{menu_matrix()}
<p class="tip">『Ordinary Shape／Astral Maze／Spiritual Thorn／Chaotic Rune』四种属特殊效果魔法，具体表现请以游戏内说明为准。<br>
结论：<b>前中期要奶</b> → 沃尔塔、塞尔维亚、泽农；<b>要尽早拿到混沌符文</b> → 阿尔姆、卡农、魔智（38级）；<b>要全魔法</b> → 只有泽农（52级补上混沌符文）。</p>
"""

# ============ 主角团招式数据 ============
# (中, 英, AP, 热量×段数, 效果, 附加, 备注)
ALICIA_MOVES = [
 ("幻影刺击","Mirage Pierce",8,"12×1","—","格挡无视","初期就有的强力招，前期清怪神器"),
 ("切入边缘","Cutting Edge",6,"10×1","—","—","低 AP 的万能垫招"),
 ("回身斩","Turn Around",5,"12×1","—","—","最便宜的起手"),
 ("交叉斩","Cross Rush",7,"3×3","浮空＋倒地","—","双效果，浮空后再打倒，AP 回复 4 倍"),
 ("三重圣战","Tri Crusade",8,"3×3","浮空","—","空中也能发，能把敌人打到很高"),
 ("深冲击","Deep Impact",6,"4×2","—","—","稳定多段"),
 ("上挑反应","Inbrileact",7,"9×1","浮空","—","早期唯一的浮空起手"),
 ("疾风窗","Ghost Wind",8,"5×3","—","—","足部判定极低，绝不要接在浮空后面"),
 ("螺旋刺击","Spiral Pierce",9,"5×3","—","—","主力输出，伤害集中在第 3 击，别按太快"),
 ("高空刃","Sky High Edge",9,"4×3","—","—","判定跨度大，接在浮空后较好打全"),
]
LENNETH_MOVES = [
 ("闪电斩","Bolt Slash",6,"10×1","倒地","—","起手；倒地后方向修正全失效"),
 ("瞬间滑行","Moment Slide",5,"12×1","—","—","最便宜"),
 ("垂直突袭","Vertical Raid",7,"6×2","浮空","—","浮空 2 段"),
 ("羽翼航行","Feather Sail",7,"12×1","浮空","—","把敌人从脚底踢上天，对飞行敌人也能用"),
 ("冷酷之力","Grim Force",6,"9×1","—","—",""),
 ("成长刺击","Growing Pierce",8,"5×3","—","—","三击威力平均，判定优于螺旋刺击，倒地敌人也打得到"),
 ("多重攻击","Multiple Attack",9,"3×4","—","—","伤害集中在第 1 击，后 3 段判定极小"),
 ("连续滑行","Succession Slide",7,"4×4","—","—","四连铲，对飞行敌人无效"),
 ("疾风猛禽","High Wind Raptor",8,"13×1","倒地","—","蕾娜丝最强招式，判定极高"),
 ("代码破坏","Code Break",8,"9×1","—","高几率即死（约25%）","杂兵杀手"),
]
HRIST_MOVES = [
 ("侧挥斩","Sideswing Cut",6,"9×1","—","—",""),
 ("存在试炼","Existence Trial",8,"3×3","—","—","初始 3 连突，判定高"),
 ("原力吸引","Force Attractor",5,"7×1","—","拉近敌人","把被打远的敌人拉回来，速度快、AP 低"),
 ("飓风弹","Hurricane Bolt",7,"10×1","浮空","—",""),
 ("超弧斩","Over Arc",6,"10×1","浮空","—",""),
 ("装甲破坏","Armor Break",7,"10×1","倒地","低几率斩断","斩断对任何敌人都有效，刷装备好用"),
 ("攀爬吸引","Climb Attractor",7,"4×2","—","拉近敌人","比原力吸引慢且贵，一般不用"),
 ("飓风突袭","Hurricane Raid",8,"6×2","浮空","—",""),
 ("下落斩","Split Down",8,"3×4","倒地","—","前 3 击判定小，敌人须在胸口～腹部高度"),
 ("进阶狂怒","Advance Furious",10,"18×1","吹飞","魔法属性+25%、格挡无视、会心上升","本作三大 BT 招式之一；自带吹飞，常把敌人打太远"),
]
BRAHMS_MOVES = [
 ("血腥指节","Bloody Knuckle",6,"10×1","—","—",""),
 ("后退流动","Backward Flow",7,"10×1","—","背击","绕背起手，倍率低但通用"),
 ("致命突袭","Deadly Raid",8,"4×3","浮空","—",""),
 ("灵魂震动","Soul Shaker",8,"4×3","—","—","判定极广，站着/爬着/飞着都能打到，但出招很慢"),
 ("超重锤","Over Hammer",7,"11×1","倒地","低几率爆击","锁定头部，爆头时约 2 倍伤害"),
 ("大地破坏","Earth Break",8,"4×3","浮空","—",""),
 ("血之钩爪","Blood Harlken",9,"4×3","—","—",""),
 ("破坏锤","Buster Hammer",8,"6×2","倒地","—","锤地技，接不朽打击的标准前置"),
 ("不朽打击","Immortal Blow",10,"2×8","浮空","—","后期主力，起跳点低，必须由锤地技接"),
 ("血雨","Blood Rain",9,"4×3","—","特殊・暗属性魔法","伤害只吃 MAG 与等级，是布拉姆斯最强招式"),
]
FREYA_MOVES = [
 ("雷霆一击","Thunder Strike",8,"3×3","—","雷附加75%","2/3 攻击力受 MAG 影响"),
 ("爆裂射击","Burst Shot",8,"3×4","浮空","炎附加75%",""),
 ("胜利之剑","Victory Sword",10,"2×6","倒地","特殊・物理",""),
 ("侧翼拍击","Side Flap",7,"12×1","—","背击",""),
 ("绯红一击","Rouge Strike",8,"3×3","—","炎附加75%",""),
 ("拍击节拍","Slap Beat",9,"2×5","—","—",""),
 ("神秘连锁","Mystic Chain",9,"3×5","—","—",""),
 ("天罚","Heavenly Punishment",42,"10×14","—","会心上升","AP 42，全游戏最贵的普通招式，合计 140 热量"),
 ("莫比乌斯滑行","Möbius Slide",10,"13×1","—","特殊・物理、背击","连协万能起手，几乎所有招式都能接"),
 ("危机点","Crisis Point",8,"2×5","倒地","格挡无视、会心上升",""),
]

def char_move_table(moves):
    rows = []
    for cn, en, ap, spec, eff, extra, note in moves:
        ht = heat_total(spec)
        rows.append(f"      <tr><td class='mv'><b>{E(cn)}</b><span>{E(en)}</span></td><td>{ap}</td>"
                    f"<td>{E(spec)}</td><td class='ht'>{ht}</td><td>{E(eff)}</td><td class='who'>{E(extra)}</td>"
                    f"<td class='who'>{E(note)}</td></tr>")
    head = ("<th>招式</th><th>AP</th><th>热量×段数</th><th>合计热量</th><th>效果</th><th>附加特性</th><th>用法备注</th>")
    return ('<div class="tblwrap"><table class="mtx wide"><thead><tr>' + head +
            "</tr></thead><tbody>\n" + "\n".join(rows) + "\n</tbody></table></div>")

combat_html = f"""
<h2>十一、招式总表与连段指南<small>COMBAT GUIDE</small></h2>
<div class="rule"></div>
<p class="legend">本节的「热量×段数」沿用日文攻略的写法：<b>前一个数字是每段增加的热量，后一个是段数</b>。例如「9×1」＝1 段、每段 9 点热量（合计 9）；「5×3」＝3 段、每段 5 点（合计 15）。<b>合计热量决定你能多快开决之技</b>，段数决定魔晶石/紫炎石的数量。</p>

<h3 class="sub">11-1　战斗的四条底层规则</h3>
<div class="grid">
  <div class="box"><h5>AP 是队伍共享的</h5><p>起始 100 点，招式 5～10 点、魔法 15～21 点、<b>冲刺一次 15 点</b>。所以一轮大概只能出 6～8 招，不是「四人各打三招」。<br>回复：移动／待机、按 <kbd>L3</kbd> 蓄力、被攻击（一次回 60）、击倒敌人、紫炎石与辉炎石。</p></div>
  <div class="box"><h5>浮空 / 倒地 / 吹飞</h5><p><b>浮空</b>：敌人所有防御加成失效，可随意追打。<br><b>倒地</b>：方向修正全部失效——我方背击 1.5 倍也跟着失效，但敌人的方向性防御同样失效。<br><b>吹飞</b>：拉开距离；撞墙弹回的瞬间补刀，伤害 ×1.5。</p></div>
  <div class="box"><h5>两种防御</h5><p><b>格挡</b>：伤害只剩 1/4，须先破坏格挡装备；部分招式与全部魔法无视格挡。<br><b>力场</b>：攻方攻击力 −3/4，只能靠连续攻击击破；<b>背后攻击无视力场</b>。所以「绕背＋无视格挡」是最强组合。</p></div>
  <div class="box"><h5>普通攻击 vs 特殊攻击</h5><p><b>普通</b>：只看 ATK 与敌方 RDM。<br><b>特殊</b>：同时吃 ATK 与 MAG，且 MAG 影响更大——这就是为什么「虚招」、布拉姆斯的「血雨」、赫尔「进阶狂怒」在高 MAG 下伤害离谱。</p></div>
</div>

<h3 class="sub">11-2　阿莉夏（轻战士・剑）</h3>
{char_move_table(ALICIA_MOVES)}
<p class="tip">瓦尔基里（真·瓦尔基里形态）招式完全相同，只是每段热量 −1 左右（如幻影刺击 11×1、螺旋刺击 4×3、高空刃 3×3），判定与用法照抄即可。</p>

<h3 class="sub">11-3　蕾娜丝（轻战士・剑）</h3>
{char_move_table(LENNETH_MOVES)}
<p class="tip">三女神里判定最优秀、出招最快的一位，连段几乎无难点，还自带全部辅助魔法。</p>

<h3 class="sub">11-4　赫尔（枪兵・长枪）</h3>
{char_move_table(HRIST_MOVES)}
<p class="tip">唯一的枪兵，武器很长但只有枪尖有判定，<b>敌人贴太近会打空</b>；浮空与吹飞招式多，所以「吸引」两招是必备的补救手段。</p>

<h3 class="sub">11-5　布拉姆斯（不死王）</h3>
{char_move_table(BRAHMS_MOVES)}
<p class="tip">全部招式以定点攻击为核心，「打上」特性极强，是唯一能把敌人稳定挑到空中反复追击的角色。出招普遍偏慢，<b>按键不要连打</b>。</p>

<h3 class="sub">11-6　芙蕾（战斗女神）</h3>
{char_move_table(FREYA_MOVES)}
<p class="tip">芙蕾的强不在单招伤害，而在<b>「莫比乌斯滑行」几乎能接上任何招式</b>的连协性；「危机点」带格挡无视＋倒地＋会心上升，是最实用的起手。</p>

<h3 class="sub">11-7　其他主角的已知招式</h3>
<div class="tblwrap"><table class="mtx wide"><thead><tr>
<th>角色</th><th>招式</th><th>要点</th></tr></thead><tbody>
<tr><td class="mv"><b>鲁法斯</b></td><td>Absolute Wave／Thunder Fall（8 AP）／Thunder Break（9 AP）</td><td class="who"><b>Thunder Fall 命中可回复 AP</b>，这是他无限连段的根本；整体雷属性专精，射程与判定都远优于一般弓手</td></tr>
<tr><td class="mv"><b>迪兰</b></td><td>High End Spark／Killing Thorn</td><td class="who">High End Spark 破部位时额外 +40% Break 概率；Killing Thorn 段数极多，是后期最高伤害来源</td></tr>
<tr><td class="mv"><b>亚琉哲</b></td><td>High Wind／Wild Break／Surging Rush</td><td class="who">Wild Break 对巨魔系特效，巨魔难打的时期极其好用</td></tr>
<tr><td class="mv"><b>雷欧娜</b></td><td>—（未收录完整招式表）</td><td class="who">以 16 段决之技与紫炎石增量为主，价值更多在离队奖励</td></tr>
<tr><td class="mv"><b>雷扎德</b></td><td>Storm Thunder／Animate Earth</td><td class="who">雷系魔法为本体，决之技为火属性大魔法</td></tr>
</tbody></table></div>

<h3 class="sub">11-8　连段模板（可照抄）</h3>

<div class="callout" style="margin-bottom:14px">
<b>通用思路：</b>①第一击务必命中（命中后敌人短时间无法防御，后续必中）→ ②用浮空技把敌人挑起来（防御加成全失效）→ ③空中用多段高判定招式 → ④热量满立刻按决之技，别等连段断。<br>
<b>AP 续航：</b>打浮空的敌人吃<b>魔晶石</b>（经验 +5%/个）；把浮空敌人砸到地面弹起吃<b>辉炎石</b>（大量回 AP）；<b>浮空后再打倒，AP 回复是平时 4 倍</b>——所以「交叉斩」这类浮空＋倒地双效果的招式很值钱。
</div>

<div class="grid">
  <div class="box"><h5>阿莉夏（4 套）</h5><p>① 幻影刺击→切入边缘→交叉斩（早期，起手破防）<br>② 三重圣战→切入边缘→疾风窗（第三击等敌人<b>完全落地</b>再按）<br>③ 疾风窗→交叉斩→螺旋刺击（中后期主力；首招对空中敌人无效，可换三重圣战）<br>④ 螺旋刺击→三重圣战→高空刃（第三击难打全，需练）</p></div>
  <div class="box"><h5>蕾娜丝（3 套）</h5><p>① 闪电斩→瞬间滑行→羽翼航行<br>② 成长刺击→垂直突袭→多重攻击（第三击在敌人降到<b>眼平线以上</b>时按）<br>③ 疾风猛禽→连续滑行→多重攻击（最强；想秒杂兵把代码破坏放首位）</p></div>
  <div class="box"><h5>赫尔（5 套）</h5><p>① 存在试炼→侧挥斩（长按）→装甲破坏<br>② 超弧斩→飓风弹→飓风突袭（三段全挑空）<br>③ 下落斩→飓风突袭→存在试炼（未拿进阶狂怒前最优）<br>④ 进阶狂怒→原力吸引→下落斩<br>⑤ 下落斩→存在试炼→进阶狂怒（最强；第三击出招慢，热量会掉一格）</p></div>
  <div class="box"><h5>布拉姆斯（5 套）</h5><p>① 后退流动→血腥指节→灵魂震动<br>② 后退流动→致命突袭→超重锤（第二→三击在敌人到<b>最高点</b>时按，提升爆击）<br>③ 后退流动→破坏锤→不朽打击（中后期标准）<br>④ 血之钩爪→血雨→大地破坏（三「投」，适合混战）<br>⑤ 血雨→不朽打击→超重锤（最强，很难连）</p></div>
</div>

<h3 class="sub">11-9　决之技连锁：热度与顺位</h3>
<p class="legend">热量满 100 才能发动；每发之后热量降到 <b>80 → 60 → 40 → 0</b>。所以第 N 发要能接下去，该角色的决之技至少要把热量补回：第 1 发 +20、第 2 发 +40、第 3 发 +60、第 4 发 +100。详细数值见 <b>10-4 表</b>。</p>
<div class="tblwrap"><table class="mtx wide"><thead><tr>
<th>顺位</th><th>需要补回</th><th>推荐人选（补回量）</th></tr></thead><tbody>
<tr><td class="mv"><b>第 1 发</b></td><td class="ht">≥20</td><td class="who">法师 Animate Earth（+35）、迪兰 Violent Rage（+28）、重战士英灵 Soul Evocation（+35）、雷扎德</td></tr>
<tr><td class="mv"><b>第 2 发</b></td><td class="ht">≥40</td><td class="who">阿莉夏（+52／+58）、雷欧娜（+52）、亚琉哲（+46）、轻战士英灵（+46）、芙蕾（+46）</td></tr>
<tr><td class="mv"><b>第 3 发</b></td><td class="ht">≥60</td><td class="who"><b>鲁法斯（+66→+76）</b>、布拉姆斯（+58，勉强）、真·瓦尔基里（+64）</td></tr>
<tr><td class="mv"><b>第 4 发</b></td><td class="ht">≥100</td><td class="who">几乎不可能，除非叠加 <b>Heat Up</b>（决之技槽增长↑）等技能</td></tr>
</tbody></table></div>
<p class="tip">另有两个常见误区：①<b>不是「按得快」就行</b>——热量满了要立刻按，但按得太早（连段还在打）会浪费段数；②<b>决之技在连锁里越靠后伤害越高</b>，所以最强的那个人要放在第 3 发。</p>

<h3 class="sub">11-10　把它变成更长的连段</h3>
<ul class="cl">
<li><b>Break Mode 是唯一能无限连的窗口。</b>破坏敌人部位会累计发动概率（装 <b>Break Up</b> 技能提升明显，迪兰的 High End Spark 破部位额外 +40%）；发动后 AP 无限、时间变慢。注意敌人 HP &lt; 50%、或剩余部位不足 75% 时无法发动，所以要<b>先在杂兵战把概率攒起来</b>。</li>
<li><b>武器「攻击回数」是硬上限。</b>回数 1 的角色一次最多 1 招，回数 3 才有 3 招——这就是为什么雷欧娜的 Valkyrie Favor（3 回）、亚琉哲的 Bahamut Tear（3 回）那么关键。</li>
<li><b>后期道具「时渡りの神器」</b>可让角色在耗尽攻击回数后继续出招（AP 消耗递增），是长连段的最后一块拼图。</li>
<li><b>技能搭配：</b>Heat Up（热量增长）、Spirit Control（紫炎石增量）、Double Edge／Triple Edge（增加判定次数）、Feint（以 ATK+MAG 计算）、Adversity／Heroism（人数差／阵亡加成）。</li>
<li><b>站位：</b>背击 1.5 倍且无视力场；正面打会被格挡掉 3/4。开打前先用冲刺绕到背后，是提升伤害最便宜的办法。</li>
</ul>
"""

party_html = """
<h2>十、主角团资料<small>MAIN PARTY</small></h2>
<div class="rule"></div>
<div class="grid">
  <div class="box"><h5>主角团 ≠ 英灵</h5><p>剧情角色每人有<b>专属 Soul Crush</b>（决之技），且<b>不能解放</b>；英灵则是同职业共用决之技、可解放换道具。两套系统的成长逻辑完全不同。</p></div>
  <div class="box"><h5>全程不离队的只有两人</h5><p>阿莉夏与鲁法斯。其余四位会按剧情离队，其中雷欧娜／亚琉哲在<b>第3章末</b>、迪兰／雷扎德在<b>第5章</b>——离队奖励全靠离队前的等级。</p></div>
  <div class="box"><h5>决之技＝Soul Crush</h5><p>只有装备标着「决之技：可」的武器才能发动。连锁时热量回复依次降到 80／60／40／0，因此<b>把高回复的角色排在后面</b>才能多接一发。</p></div>
  <div class="box"><h5>唯一能物质化英灵的人</h5><p>只有阿莉夏（希尔梅利亚）能触碰遗物召唤英灵，也只有她会用「光子」结晶化敌人并交换位置——这既是解谜与取宝手段，也是变相的二段跳。</p></div>
</div>

<h3 class="sub">10-1　加入与离队时间轴</h3>
<div class="tblwrap"><table class="mtx wide"><thead><tr>
<th>角色</th><th>职业</th><th>加入</th><th>离队</th><th>备注</th></tr></thead><tbody>
<tr><td class="mv"><b>阿莉夏</b><span>Alicia</span></td><td>轻战士（剑）</td><td>第1章开始</td><td class="ini">不离队</td><td class="who">与希尔梅利亚共用身体；结局成为「真·瓦尔基里」</td></tr>
<tr><td class="mv"><b>鲁法斯</b><span>Rufus</span></td><td>弓战士（弓）</td><td>第1章　港町佐鲁迪</td><td class="ini">不离队</td><td class="who">加入时 Lv1，短弓／皮甲／皮手套，无初始技能。世界树之顶一度被夺走身体后重新物质化</td></tr>
<tr><td class="mv"><b>迪兰</b><span>Dylan</span></td><td>重战士（大剑）</td><td>第1章　王家地下道（物质化）</td><td>第5章　与赫尔之战后</td><td class="who">唯一可长期实体化的英灵；体内寄宿不死王布拉姆斯</td></tr>
<tr><td class="mv"><b>雷欧娜</b><span>Leone</span></td><td>轻战士（剑）</td><td>第3章　塞尔德贝鲁克山岳遗迹</td><td>第3章末（奉龙殿之后）</td><td class="who">真身是女武神赫尔（Hrist）的化身</td></tr>
<tr><td class="mv"><b>亚琉哲</b><span>Arngrim</span></td><td>重战士（大剑）</td><td>第3章　同上</td><td>第3章末 → 第5章末瓦尔哈拉再登场</td><td class="who">红莲迷宫第 8 层可再次加入</td></tr>
<tr><td class="mv"><b>雷扎德</b><span>Lezard Valeth</span></td><td>魔术师（杖）</td><td>第2章　迪潘城脱出时</td><td>第5章（与迪兰同时）</td><td class="who">来自未来的雷扎德；终盘成为最终 Boss</td></tr>
<tr><td class="mv"><b>布拉姆斯</b><span>Brahms</span></td><td>特殊（不死王）</td><td>第5章　由迪兰体内现身</td><td>剧情后离队</td><td class="who">红莲迷宫中可再加入</td></tr>
<tr><td class="mv"><b>赫尔</b><span>Hrist</span></td><td>枪兵（长枪）</td><td>第6章　雷扎德之塔（临时）</td><td>打倒雷扎德后</td><td class="who">红莲迷宫第 7 层可再加入；唯一使用长枪的角色</td></tr>
<tr><td class="mv"><b>三女神＋芙蕾</b><span>Lenneth / Silmeria / Freya</span></td><td>弓手／特殊</td><td>红莲迷宫</td><td>—</td><td class="who">打败奥丁后三女神分别加入；芙蕾击破后加入</td></tr>
</tbody></table></div>

<h3 class="sub">10-2　核心六人档案</h3>

<article class="card" style="--c:#8fd0ff">
  <header><h4>阿莉夏／希尔梅利亚</h4><p class="alias">Alicia／Silmeria<span class="pill">轻战士（剑）</span><span class="pill prob">全程在队</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Nibelung Valesti One（8 段／热量+52，第1～4章）→ Two（8 段／+58，第5章中段起）</dd></div>
    <div><dt>专属能力</dt><dd>物质化英灵；光子（结晶化＋位置交换，可当二段跳）</dd></div>
    <div><dt>特性</dt><dd>变身「真·瓦尔基里」后可使用<b>Nibelung Valesti Three</b>（9 段／+64）</dd></div>
    <div class="wide"><dt>点评</dt><dd>输出中等，但功能无可替代。最终形态的决之技是本作最强：<b>无论排在连锁第几位，都能把热量补回 100</b>，等于多打一发。</dd></div>
  </dl>
  <p class="note">探索时善用光子：把敌人结晶化后交换位置，可以跨过无法跳上的地形，很多宝箱只能这样拿。</p>
</article>

<article class="card" style="--c:#d5a8ff">
  <header><h4>鲁法斯</h4><p class="alias">Rufus<span class="pill">弓战士（弓）</span><span class="pill prob">全程在队</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Blinding Blaze One（12 段／+66）→ Two（18 段／+76，第5章中段起）</dd></div>
    <div><dt>初始状态</dt><dd>Lv1／短弓・皮甲・皮手套／无初始技能</dd></div>
    <div><dt>特性</dt><dd>雷属性专精；<b>Thunder Fall 命中可回复 AP</b></dd></div>
    <div class="wide"><dt>点评</dt><dd>公认本篇最强弓手，招式习得顺序极顺，18 段决之技＋高热量回复是「无限连段」的核心。唯一缺点是起步 Lv1，前期要靠他养 AP。</dd></div>
  </dl>
  <p class="note">半精灵，靠米德加德之戒（Ring of Mylinn）不老不死——奥丁留着他只是为了当备用肉体，这是他参战的真正理由。</p>
</article>

<article class="card" style="--c:#ff9f7a">
  <header><h4>迪兰</h4><p class="alias">Dylan<span class="pill">重战士（大剑）</span><span class="pill prob">第1～5章</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Violent Rage（6 段／+28）</dd></div>
    <div><dt>特性</dt><dd>可装备 Tyrfing 等最强重剑；「Killing Thorn」段数与倍率极高</dd></div>
    <div class="wide"><dt>点评</dt><dd>前期会被英灵重战士压过，但高等级后是<b>伤害最高的重战士</b>。红莲迷宫再加入时等级＝离队时等级，因此提前练高他就是提前拿到最强重战。</dd></div>
  </dl>
  <p class="note">生前是150年前迪潘的重战士，对迪潘的忠诚近乎顽固——所以看到有人对公主不敬就会炸毛。</p>
</article>

<article class="card" style="--c:#8fd0ff">
  <header><h4>雷欧娜</h4><p class="alias">Leone<span class="pill">轻战士（剑）</span><span class="pill prob">第3章</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Sublime Horn（16 段／+52）</dd></div>
    <div><dt>初始技能</dt><dd>紫炎石增量（Spirit Control）</dd></div>
    <div class="wide"><dt>点评</dt><dd>段数不错、起手很稳，但成长天花板低于塞蕾斯等英灵。她的真正价值是<b>离队时按等级给的武器</b>——务必在第3章末前拉到 Lv40。</dd></div>
  </dl>
  <p class="note">真身是女武神赫尔，受奥丁之命跟踪希尔梅利亚找龙之宝珠；后来逐渐真的把阿莉夏当妹妹看待。</p>
</article>

<article class="card" style="--c:#ff9f7a">
  <header><h4>亚琉哲</h4><p class="alias">Arngrim<span class="pill">重战士（大剑）</span><span class="pill prob">第3章／第5章末起</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Final Blast（12 段／+46）</dd></div>
    <div><dt>代表招式</dt><dd>High Wind／Wild Break／Surging Rush</dd></div>
    <div class="wide"><dt>点评</dt><dd>所有重战士中<b>攻击成长最高</b>，决之技也是重战士里最强的，适合「决之技连携」打法；单发倍率不如迪兰，但综合更稳。<b>离队前请练到 Lv40 拿 Bahamut Tear。</b></dd></div>
  </dl>
  <p class="note">Wild Break 对巨魔系特别有效，在巨魔很难打的时期几乎是解场神器。</p>
</article>

<article class="card" style="--c:#d5a8ff">
  <header><h4>雷扎德·瓦雷斯</h4><p class="alias">Lezard Valeth<span class="pill">魔术师（杖）</span><span class="pill prob">第2～5章</span></p></header>
  <dl>
    <div><dt>决之技</dt><dd>Animate Earth（炎属性・5 段／+35）</dd></div>
    <div><dt>特性</dt><dd>最早学会 Chaotic Rune；HP 成长高于一般法师</dd></div>
    <div class="wide"><dt>点评</dt><dd>菜单魔法数量偏少，本篇只能算过渡法师；但他的离队奖励（贤者之石碎片／何蒙库鲁斯之种）非常实用，<b>值得练到 Lv45</b>。</dd></div>
  </dl>
  <p class="note">本作登场的雷扎德来自未来，目的自始至终只有一个——蕾娜斯。</p>
</article>

<h3 class="sub">10-3　离队奖励表（★最重要的一张表）</h3>
<div class="tblwrap"><table class="mtx wide"><thead><tr>
<th>角色</th><th>离队时机</th><th>等级门槛</th><th>获得武器／道具</th><th>性能</th></tr></thead><tbody>
<tr><td class="mv"><b>雷欧娜</b><span>Leone</span></td><td>第3章末</td><td class="prob">Lv35</td><td>裂刀 Farewell（裂刀ファーウェル）</td><td class="who">ATK210／HIT+30／攻击3回／决之技可／决之技伤害+30%</td></tr>
<tr><td class="mv"><b>雷欧娜</b><span>Leone</span></td><td>第3章末</td><td class="prob">Lv40</td><td>Valkyrie Favor（ヴァルキリーフェイバー）</td><td class="who">ATK500／HIT+50／攻击3回／ATK+5%／决之技可</td></tr>
<tr><td class="mv"><b>亚琉哲</b><span>Arngrim</span></td><td>第3章末</td><td class="prob">Lv35</td><td>Dragon Slayer 改</td><td class="who">ATK200／攻击3回／对龙系特效／决之技可</td></tr>
<tr><td class="mv"><b>亚琉哲</b><span>Arngrim</span></td><td>第3章末</td><td class="prob">Lv40</td><td>Bahamut Tear（バハムートティア）</td><td class="who">ATK600／攻击3回／对龙系特效／决之技可</td></tr>
<tr><td class="mv"><b>迪兰</b><span>Dylan</span></td><td>第5章（赫尔战后）</td><td class="prob">Lv40</td><td>不死者王之剑</td><td class="who">ATK260／攻击2回／攻击时一定几率吸收HP</td></tr>
<tr><td class="mv"><b>迪兰</b><span>Dylan</span></td><td>第5章（赫尔战后）</td><td class="prob">Lv45</td><td>被压迫者之剑（虐げられし者の剣）</td><td class="who">ATK850／攻击2回／决之技可（布拉姆斯也能装备）</td></tr>
<tr><td class="mv"><b>雷扎德</b><span>Lezard</span></td><td>第5章（同上）</td><td class="prob">Lv40</td><td>贤者之石碎片</td><td class="who">MAG100／攻击时一定几率把敌人传送出场外</td></tr>
<tr><td class="mv"><b>雷扎德</b><span>Lezard</span></td><td>第5章（同上）</td><td class="prob">Lv45</td><td>何蒙库鲁斯之种（ホムンクルスの種）</td><td class="who">全属性耐性 +20%</td></tr>
</tbody></table></div>
<p class="tip"><b>要点：</b>第3章末的奉龙殿是本作最好的练级场，务必把雷欧娜与亚琉哲推到 <b>Lv40</b>；第5章前把迪兰与雷扎德推到 <b>Lv45</b>。这四把武器能一路用到红莲迷宫。<br>
二周目所有门槛再 <b>+5 级</b>（即 Lv40／45／50）。若走「压等级练技能」打法，记得先领完奖励再压级。</p>

<h3 class="sub">10-4　Soul Crush（决之技）一览</h3>
<div class="tblwrap"><table class="mtx wide"><thead><tr>
<th>角色</th><th>Soul Crush</th><th>段数</th><th>热量回复</th><th>备注</th></tr></thead><tbody>
<tr><td class="mv"><b>阿莉夏</b></td><td>Nibelung Valesti One</td><td>8</td><td>+52</td><td class="who">第1～4章</td></tr>
<tr><td class="mv"><b>阿莉夏</b></td><td>Nibelung Valesti Two</td><td>8</td><td>+58</td><td class="who">第5章中段起</td></tr>
<tr><td class="mv"><b>鲁法斯</b></td><td>Blinding Blaze One</td><td>12</td><td>+66</td><td class="who">第1章～第5章中段</td></tr>
<tr><td class="mv"><b>鲁法斯</b></td><td>Blinding Blaze Two</td><td>18</td><td>+76</td><td class="who">第5章中段起</td></tr>
<tr><td class="mv"><b>迪兰</b></td><td>Violent Rage</td><td>6</td><td>+28</td><td class="who">段数少、回复低，不适合当连锁先手</td></tr>
<tr><td class="mv"><b>雷欧娜</b></td><td>Sublime Horn</td><td>16</td><td>+52</td><td class="who">轻战士里段数最多</td></tr>
<tr><td class="mv"><b>亚琉哲</b></td><td>Final Blast</td><td>12</td><td>+46</td><td class="who">重战士系最强决之技</td></tr>
<tr><td class="mv"><b>雷扎德</b></td><td>Animate Earth（炎）</td><td>5</td><td>+35</td><td class="who">与普索隆／泽农同款大魔法</td></tr>
<tr><td class="mv"><b>布拉姆斯</b></td><td>Bloody Curse</td><td>21</td><td>+58</td><td class="who">段数全角色最高之一</td></tr>
<tr><td class="mv"><b>赫尔／蕾娜丝／希尔梅利亚</b></td><td>Nibelung Valesti Two</td><td>8</td><td>+58</td><td class="who">三女神共用同一招</td></tr>
<tr><td class="mv"><b>真·瓦尔基里</b></td><td>Nibelung Valesti Three</td><td>9</td><td>+64</td><td class="who"><b>无视连锁位置直接补满热量</b>，全游戏最强</td></tr>
<tr><td class="mv"><b>英灵・轻战士</b></td><td>Whirling Ripper</td><td>12</td><td>+46</td><td class="who">旧译 Wheeling Ripper</td></tr>
<tr><td class="mv"><b>英灵・重战士</b></td><td>Soul Evocation</td><td>4</td><td>+35</td><td class="who">段数最少</td></tr>
<tr><td class="mv"><b>英灵・弓战士</b></td><td>Pulverizing Storm</td><td>20</td><td>+57</td><td class="who">旧译 Crumble Gust</td></tr>
</tbody></table></div>
<p class="tip">连锁规则：第 1 发之后热量降到 80、第 2 发降到 60、第 3 发降到 40、第 4 发归零。所以<b>先放段数多、回复高的（鲁法斯、布拉姆斯、雷欧娜），最后放真·瓦尔基里</b>，能稳定打出 3～4 连 Soul Crush。</p>

<h3 class="sub">10-5　配队与培养建议</h3>
<div class="callout">
<b>第3章是本作最大的分水岭</b>：奉龙殿练级 → 雷欧娜／亚琉哲离队 → 领取 Lv40 奖励。练级时可用「トレーニング（经验1.5倍、全能力−20%）＋经验系封印石」，配合巨人蟹／龙僵尸，效率最高。<br>
<b>常规四人推荐</b>：阿莉夏（功能＋收尾）／鲁法斯（AP 回复＋18 段决之技）／迪兰或亚琉哲（爆发）／一名法师（法兰特、泽农或雷扎德）。<br>
<b>不要过度依赖主角团</b>：迪兰、雷扎德会在第5章离队，中期务必备好重战士与法师英灵；反之，红莲迷宫里迪兰、亚琉哲、三女神、芙蕾都会回来，前期练他们的等级不会白费。<br>
<b>红莲迷宫再加入的等级</b>＝离队时的等级，所以「先练高再放走」对迪兰尤其划算。
</div>
"""

cnt = stat_counts()

HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>《北欧女神2：希尔梅莉亚》英灵（Einherjar）完全资料集</title>
<style>
  :root {{
    --bg:#0d1220; --bg2:#141b2d; --line:#2a3550; --ink:#e8eef8; --dim:#93a1bd;
    --gold:#d8b465; --gold2:#8a6b2e;
  }}
  * {{ box-sizing:border-box; }}
  body {{
    margin:0; padding:0 0 80px; background:
      radial-gradient(1200px 600px at 50% -200px, #1b2540 0%, transparent 70%),
      linear-gradient(180deg,#0d1220 0%, #0a0e18 100%);
    color:var(--ink); font-family:"Songti SC","Noto Serif CJK SC","Source Han Serif SC",Georgia,"Times New Roman",serif;
    line-height:1.7; -webkit-font-smoothing:antialiased;
  }}
  .wrap {{ max-width:1080px; margin:0 auto; padding:0 22px; }}
  header.hero {{ text-align:center; padding:64px 0 30px; }}
  .kicker {{ letter-spacing:.5em; font-size:12px; color:var(--gold); text-transform:uppercase; }}
  h1 {{ font-size:clamp(26px,4.6vw,44px); margin:14px 0 6px; letter-spacing:.04em;
       background:linear-gradient(180deg,#fff 10%,var(--gold) 90%); -webkit-background-clip:text; background-clip:text; color:transparent; }}
  .sub {{ color:var(--dim); font-size:14px; margin:0; }}
  .metabar {{ display:flex; flex-wrap:wrap; gap:10px; justify-content:center; margin:26px 0 0; }}
  .metabar div {{ border:1px solid var(--line); border-radius:999px; padding:6px 16px; font-size:13px; color:var(--dim); background:rgba(255,255,255,.02); }}
  .metabar b {{ color:var(--gold); font-size:15px; }}
  h2 {{ font-size:20px; margin:56px 0 6px; padding-left:12px; border-left:3px solid var(--gold); letter-spacing:.06em; }}
  h2 small {{ display:block; font-size:12px; color:var(--dim); letter-spacing:.12em; font-weight:400; margin-top:4px; }}
  .rule {{ height:1px; background:linear-gradient(90deg,var(--gold2),transparent); margin:10px 0 22px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:14px; }}
  .box {{ border:1px solid var(--line); border-radius:12px; padding:14px 16px; background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,0)); }}
  .box h5 {{ margin:0 0 6px; font-size:14px; color:var(--gold); letter-spacing:.05em; }}
  .box p {{ margin:0; font-size:13.5px; color:#c6d2e6; }}
  ul.cl {{ margin:6px 0 0; padding-left:18px; font-size:14px; color:#c6d2e6; }}
  ul.cl li {{ margin:5px 0; }}
  kbd {{ background:#1d2942; border:1px solid var(--line); border-radius:5px; padding:1px 7px; font-size:12px; color:var(--gold); font-family:inherit; }}
  /* 表格 */
  .toolbar {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin:16px 0 12px; }}
  .toolbar button {{
    font-family:inherit; font-size:13px; padding:6px 14px; border-radius:999px; cursor:pointer;
    background:transparent; color:var(--dim); border:1px solid var(--line); transition:.18s;
  }}
  .toolbar button.on, .toolbar button:hover {{ color:#0d1220; background:var(--gold); border-color:var(--gold); }}
  .tblwrap {{ overflow-x:auto; border:1px solid var(--line); border-radius:12px; }}
  table {{ width:100%; border-collapse:collapse; font-size:13.5px; min-width:820px; }}
  thead th {{ position:sticky; top:0; background:#16203a; color:var(--gold); font-weight:600; text-align:left;
             padding:11px 12px; border-bottom:1px solid var(--line); white-space:nowrap; font-size:13px; letter-spacing:.04em; }}
  tbody td {{ padding:9px 12px; border-bottom:1px solid rgba(42,53,80,.55); vertical-align:top; color:#d3dcec; }}
  tbody tr:hover {{ background:rgba(216,180,101,.06); }}
  td.num {{ color:#6e7c99; font-variant-numeric:tabular-nums; }}
  td.nm b {{ color:#fff; font-size:14px; }}
  td.nm .jp {{ display:block; font-size:11.5px; color:#7d8cab; letter-spacing:.02em; }}
  td.prob {{ color:var(--gold); font-variant-numeric:tabular-nums; white-space:nowrap; }}
  .tag {{ display:inline-block; font-size:11.5px; padding:1px 9px; border-radius:999px; white-space:nowrap;
          color:var(--c); border:1px solid color-mix(in srgb, var(--c) 45%, transparent); background:color-mix(in srgb, var(--c) 10%, transparent); }}
  /* 迷宫卡片 */
  section.dun {{ margin:30px 0 0; }}
  section.dun h3 {{ font-size:17px; margin:0 0 4px; display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; letter-spacing:.05em; }}
  section.dun h3 .dot {{ width:8px; height:8px; border-radius:50%; background:var(--gold); box-shadow:0 0 10px var(--gold); }}
  section.dun h3 em {{ font-size:12px; color:var(--dim); font-style:normal; letter-spacing:.08em; }}
  .relic {{ font-size:13px; color:var(--gold); margin:8px 0 10px; }}
  .card {{ border:1px solid var(--line); border-left:3px solid var(--c); border-radius:10px;
           padding:14px 16px 12px; margin:0 0 12px; background:linear-gradient(180deg,rgba(255,255,255,.03),rgba(255,255,255,.005)); }}
  .card header {{ display:flex; align-items:baseline; gap:12px; flex-wrap:wrap; }}
  .card h4 {{ margin:0; font-size:17px; color:#fff; letter-spacing:.05em; }}
  .alias {{ margin:0; font-size:12px; color:var(--dim); display:flex; gap:8px; align-items:center; flex-wrap:wrap; }}
  .pill {{ font-size:11.5px; padding:1px 9px; border-radius:999px; border:1px solid color-mix(in srgb, var(--c) 50%, transparent); color:var(--c); }}
  .pill.prob {{ color:var(--gold); border-color:rgba(216,180,101,.45); }}
  .card dl {{ margin:11px 0 0; display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:4px 20px; }}
  .card dl > div {{ display:flex; gap:8px; font-size:13px; border-bottom:1px dashed rgba(42,53,80,.6); padding:4px 0; }}
  .card dl > div.wide {{ grid-column:1/-1; }}
  .card dt {{ color:#8c9ab8; flex:0 0 auto; min-width:96px; }}
  .card dd {{ margin:0; color:#dbe4f3; }}
  .none {{ color:#4c5a78; }}
  .note {{ margin:11px 0 0; font-size:13px; color:#a9b8d2; background:rgba(216,180,101,.055);
           border-left:2px solid rgba(216,180,101,.5); padding:7px 12px; border-radius:0 6px 6px 0; }}
  .callout {{ border:1px solid rgba(216,180,101,.35); background:rgba(216,180,101,.06); border-radius:12px; padding:16px 18px; font-size:13.5px; color:#dde5f2; }}
  .callout b {{ color:var(--gold); }}
  /* 技能对照 */
  h3.sub {{ font-size:15.5px; margin:30px 0 10px; color:var(--gold); letter-spacing:.06em; padding-bottom:6px;
            border-bottom:1px solid rgba(216,180,101,.22); }}
  table.mtx {{ min-width:0; font-size:12.5px; }}
  table.mtx thead th.col {{ text-align:center; padding:9px 6px; font-size:12px; color:#c8d3e6; letter-spacing:0; }}
  table.mtx td {{ text-align:center; padding:6px 6px; white-space:nowrap; }}
  table.mtx td.mv {{ text-align:left; white-space:nowrap; }}
  table.mtx td.mv b {{ color:#eef3fb; font-weight:600; }}
  table.mtx td.mv span {{ display:block; font-size:10.5px; color:#6e7c99; letter-spacing:.01em; }}
  table.mtx td.who {{ text-align:left; color:#a9b8d2; font-size:12px; white-space:normal; min-width:220px; }}
  table.mtx td.stick, table.mtx th.stick {{ position:sticky; left:0; background:#101828; z-index:2; }}
  table.mtx thead th.stick {{ background:#16203a; }}
  table.mtx td.ht {{ color:var(--gold); font-variant-numeric:tabular-nums; }}
  table.mtx td.ini {{ color:var(--gold); font-weight:700; background:rgba(216,180,101,.09); }}
  table.wide td {{ padding:7px 10px; }}
  .tip {{ font-size:12.5px; color:#93a1bd; margin:10px 0 0; padding-left:12px; border-left:2px solid rgba(216,180,101,.4); }}
  .legend {{ font-size:12.5px; color:#93a1bd; margin:0 0 12px; }}
  .lg {{ display:inline-block; min-width:22px; text-align:center; border-radius:4px; padding:0 6px;
         background:#1d2942; color:#c8d3e6; font-size:12px; margin:0 2px; }}
  .lg.ini-lg {{ color:var(--gold); background:rgba(216,180,101,.14); }}
  footer {{ margin-top:56px; padding-top:18px; border-top:1px solid var(--line); font-size:12px; color:#6e7c99; }}
  @media (max-width:640px) {{ .card dl {{ grid-template-columns:1fr; }} body {{ font-size:15px; }} }}
</style>
</head>
<body>
<div class="wrap">

<header class="hero">
  <div class="kicker">Valkyrie Profile 2 · Silmeria</div>
  <h1>英灵（Einherjar）完全资料集</h1>
  <p class="sub">北欧女神2：希尔梅莉亚 · 全 40 名战魂 ＋ 主角团 · 遗物位置 · 出现率 · 生卒年 · 解放回馈 · 招式与决之技</p>
  <div class="metabar">
    <div>英灵总数 <b>40</b></div>
    <div>单周目上限 <b>20</b></div>
    <div>轻战士 <b>{cnt[L]}</b></div>
    <div>重战士 <b>{cnt[H]}</b></div>
    <div>弓战士 <b>{cnt[A]}</b></div>
    <div>魔术师 <b>{cnt[M]}</b></div>
    <div>主角团 <b>7</b></div>
  </div>
</header>

<h2>一、机制速览<small>SYSTEM</small></h2>
<div class="rule"></div>
<div class="grid">
  <div class="box"><h5>物质化（MATERIALIZE）</h5><p>英灵之魂本就在希尔梅莉亚体内，触碰迷宫中的「遗物」即可让其物质化加入。已加入的角色不会重复出现。</p></div>
  <div class="box"><h5>随机三选一</h5><p>每处遗物对应 <b>2～3 名</b>同职业英灵，只能随机得到其中 1 名。想要特定角色请先存档，调查后选「否」再重试。</p></div>
  <div class="box"><h5>加入等级</h5><p>约为队伍等级最高的 6 人平均值，并带有 ±10% 的浮动。技能与初始装备固定，魔法/招式按等级习得。</p></div>
  <div class="box"><h5>解放（RELEASE）</h5><p>练到「加入等级＋5」即可解放，让英灵作为人类重返人间。解放后离开队伍，<b>本作内无法收回</b>（红莲迷宫也不行）。</p></div>
  <div class="box"><h5>职业配额</h5><p>若把全部遗物都拿到手，最终可得：轻战士 4、重战士 4、弓战士 5、魔术师 7。法师名额最多，因此法师常有「无选择」的固定角色。</p></div>
  <div class="box"><h5>不解放也可以</h5><p>本作没有前作的神界评价惩罚，全部留着自用完全可行，只是在红莲迷宫前少了一批强化道具。</p></div>
</div>

<h2>二、40 名英灵速查表<small>ROSTER</small></h2>
<div class="rule"></div>
<div class="toolbar">
  <button class="on" data-f="all">全部</button>
  <button data-f="{L}">{L}</button>
  <button data-f="{H}">{H}</button>
  <button data-f="{A}">{A}</button>
  <button data-f="{M}">{M}</button>
  <span style="font-size:12px;color:#6e7c99;margin-left:6px">（按迷宫攻略顺序排列）</span>
</div>
<div class="tblwrap">
  <table id="roster">
    <thead><tr><th>#</th><th>名称</th><th>职业</th><th>遗物所在</th><th>出现率</th><th>生卒年</th><th>初始技能</th><th>最值得注意的回馈</th></tr></thead>
    <tbody>
{table_rows()}
    </tbody>
  </table>
</div>

<h2>三、逐人详细资料<small>DOSSIER</small></h2>
<div class="rule"></div>
<p style="font-size:13px;color:#8c9ab8;margin:0 0 6px">「解放回馈」三个栏目分别对应：<kbd>第4章之前</kbd> 与她/他交谈 / <kbd>第5章以后</kbd> / <kbd>红莲迷宫开放后</kbd>。同一时期只能领一次，且装备（饰品除外）会被带走。</p>
{cards()}

<h2>四、解放回馈与推荐装备<small>RELEASE GEAR</small></h2>
<div class="rule"></div>
<div class="grid">
  <div class="box"><h5>能力结晶（按最高项判定）</h5><p>ATK 最高 → <b>绯炎石</b>（STR・DEX +20）<br>MAG 最高 → <b>苍炎石</b>（INT・CON +20）<br>RDM 最高 → <b>翠炎石</b>（HP +200、AGL +20）<br><span style="color:#8c9ab8;font-size:12.5px">判定时不含饰品数值。</span></p></div>
  <div class="box"><h5>知识类道具（按装备总和换算）</h5><p>剑士知识（STR+5）／魔术师知识（INT+5）／弓斗士知识（DEX+5）／盗贼知识（AGL+5）／重战士知识（CON+5）／安布罗希亚（HP+100）——数量与送出去的装备强化值成正比，单项上限 99。各指南对具体对应数值的说法略有出入，实战可按「武器/防具堆高主属性再解放」理解。</p></div>
  <div class="box"><h5>性价比最高的解放对象</h5><p>① <b>克拉德</b>：银之克拉德（ATK130 大剑，能用到很后面）<br>② <b>琪尔克</b>：克拉德之铠（稀有防具）<br>③ <b>米特拉 / 卡农 / 塞尔维亚 / 伊吉斯</b>：必得角色，回馈稳定（圣水、贵族灵药、炼金术之书）<br>④ <b>菲蕾丝</b>：金之卵 / 30 万 OTH</p></div>
  <div class="box"><h5>时机建议</h5><p>越晚解放、装备越好，得到的结晶与知识越多。想最大化收益，可在第 4 章末（迪潘城下町商店）或红莲迷宫前统一「吃人」；纯为强化道具时，优先解放不会再出场的角色。</p></div>
</div>

<h2>五、职业共通的决之技与大魔法<small>CLASS SHARED</small></h2>
<div class="rule"></div>
<div class="grid">
  <div class="box"><h5>决之技（Finisher）</h5><p>轻战士：<b>Whirling Ripper</b>（12 段，热量+46）<br>重战士：<b>Soul Evocation</b>（4 段，+35）<br>弓战士：<b>Pulverizing Storm</b>（20 段，+57）<br><span style="color:#8c9ab8;font-size:12.5px">早期英译资料写作 Wheeling Ripper／Crumble Gust，指同一招式。</span><br>同职业英灵共用决之技；第十个通常攻击需在红莲迷宫开箱取得（Second Ruin／Sonic Edge／Buster Shoot，同职业通用）。</p></div>
  <div class="box"><h5>大魔法（Greater Magic）</h5><p><b>Animate Earth</b>（炎・5 段・热量+35）／<b>Tidal Wave</b>（冰・2 段・+68）／<b>Maleficent Harm</b>（土・2 段・+61）／<b>Gravity Blessing</b>（雷・1 段・+30）<br><b>Pale Flare</b>（暗・8 段・需「默示录之杖」）／<b>Phantom Destruction</b>（圣・8 段・需「圣杖 Telos」）。<br><span style="color:#8c9ab8;font-size:12.5px">旧译名：Grand Trigger／Cloudy Harm／Precede Gravity／Phantom Distraction，为同一招式。</span><br>大魔法可作为连段的第三段收尾，是法师的主要价值之一。</p></div>
  <div class="box"><h5>战魂的「真实」</h5><p>本作英灵没有专属剧情线，人物性格靠三处补完：菜单里的传记、特定组队时的<b>战斗前对话</b>、解放后在城镇/迷宫重逢时的台词。传记多半是「后世流传的版本」，与本人说法常有出入（例如菲蕾丝自称 17 岁）。</p></div>
</div>

<h2>六、每处遗物怎么选<small>RECOMMENDATION</small></h2>
<div class="rule"></div>
<div class="callout">
<b>王家地下道</b>：轻战士选 <b>莉雪露</b>（数值最高，回馈经验结晶）；重战士选 <b>克拉德</b>（银之克拉德）。<br>
<b>塞尔德贝鲁克山岳遗迹</b>：轻战士强烈推荐 <b>塞蕾斯</b>（刺魂即死＋稀有初始技能）；法师 <b>阿尔姆</b>（混沌符文）或 <b>沃尔塔</b>（土系大魔法、前中期奶量）。<br>
<b>苍枯之森</b>：<b>纱绀</b> 与 <b>克莉丝蒂</b> 差异极小，想省时间取 90% 的纱绀。<br>
<b>图尔根矿山</b>：即战力选 <b>莉莉亚</b>，长线养成选 <b>米莉蒂亚</b>。<br>
<b>阿尔杜拉水上神殿</b>：弓手首选 <b>菲蕾丝</b>（虚招＋高 INT＋金之卵）；法师必得 <b>卡农</b>。<br>
<b>萨玛沙漠</b>：<b>迪恩</b>（抗性好）或 <b>赞德</b>（20%，回馈战乙女吊坠）。<br>
<b>苏鲁特火山洞窟</b>：法师 <b>法兰特</b>（数值优于普索隆）；弓手 <b>阿尔卡纳</b>（英雄主义清场）。<br>
<b>昏き妄执之馆</b>：必得 <b>塞尔维亚</b>，初始『弑神者』后期很值。<br>
<b>克劳萨斯森林遗迹</b>：重战士 <b>阿多尼斯</b>；轻战士若冲道具就选 <b>琪尔克</b>（克拉德之铠），要战力选 <b>拉希卡</b>。<br>
<b>龙之墓场</b>：要数值取 <b>莉迪亚</b>，要好按的范围技取 <b>阿特蕾西娅</b>。<br>
<b>奉龙殿</b>：法师 <b>泽农</b>（全魔法＋最高 INT）或 <b>魔智</b>（10%，大魔法更好）；重战士 <b>基尔姆</b>（HP/CON 顶级）、<b>杰拉德</b>（屠龙）、<b>埃伦</b>（招式顺手）三选一看需求；轻战士 <b>克雷森特</b> 数值更高。<br>
<b>斯卡维亚溪谷</b>：必得 <b>伊吉斯</b>，回馈炼金术之书。
</div>

{skills_html}

{party_html}

{combat_html}

<footer>
  资料整理：综合《北欧女神2：希尔梅莉亚》日英双语攻略资料（Eclesis 英灵清单、せいじゅ／zapanet／blue-gem 日文攻略、中文流程攻略）核对而成。<br>
  说明：本作无官方中文版，文中中文名为民间常用译法（英文名取自国际版，日文名取自日版）；出现率、生卒年（大陆历）、回馈道具为攻略资料统计值，个别版本/复刻可能有差异。<br>
  招式 AP・段数・判定范围・特殊效果 与习得等级矩阵，据 2006 年日版/国际版攻略资料（Eclesis 英灵清单）整理；部分版本复刻可能有微调。
</footer>

</div>
<script>
  const btns = document.querySelectorAll('.toolbar button');
  const rows = document.querySelectorAll('#roster tbody tr');
  btns.forEach(b => b.addEventListener('click', () => {{
    btns.forEach(x => x.classList.remove('on'));
    b.classList.add('on');
    const f = b.dataset.f;
    rows.forEach(r => {{ r.style.display = (f === 'all' || r.dataset.cls === f) ? '' : 'none'; }});
  }}));
</script>
</body>
</html>
"""

# HTML/CSV 是给人看的派生资料，不是 App 的数据来源（App 只读 assets/data 下的 JSON）。
# 早期写死为沙箱路径 /home/user，换机器即 FileNotFoundError，故改为相对脚本定位，
# 并允许用环境变量 VP2_DATA_DIR 改写到别处。
OUT_DIR = os.environ.get("VP2_DATA_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(OUT_DIR, exist_ok=True)

out_html = os.path.join(OUT_DIR, "北欧女神2_英灵资料集.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(HTML)

# CSV
with open(os.path.join(OUT_DIR, "北欧女神2_英灵一览.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["序号", "中文名", "英文名", "日文名", "职业", "遗物所在", "遗物位置", "出现率",
                "生卒年(大陆历)", "初始技能", "属性抗性", "大魔法", "解放后所在",
                "回馈(第4章前)", "回馈(第5章后)", "回馈(红莲开放后)", "战斗对话对象", "点评"])
    for i, d in enumerate(D, 1):
        w.writerow([i, d["cn"], d["en"], d["jp"], d["cls"], d["dun"], d["relic"], d["prob"],
                    d["year"], d["skill"], d["resist"], d["gm"], d["after"],
                    d["items"][0], d["items"][1], d["items"][2], d["conv"], d["note"]])

# 技能习得表 CSV（长表格式，便于排序筛选）
with open(os.path.join(OUT_DIR, "北欧女神2_技能习得表.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["职业", "角色", "招式(英)", "招式(中)", "AP", "习得等级"])
    for cls_name, moves, chars in [("轻战士", SW_MOVES, SW_CHARS), ("重战士", GS_MOVES, GS_CHARS),
                                   ("弓战士", BW_MOVES, BW_CHARS), ("魔术师(攻击魔法)", MG_MOVES, MG_CHARS)]:
        for ccn, cen, d in chars:
            for m in moves:
                en, cn = m[0], m[1]
                ap = m[2]
                if en in d:
                    lv = "初" if d[en] == 0 else str(d[en])
                    w.writerow([cls_name, ccn, en, cn, ap, lv])
    for ccn, cen, d in MENU_CHARS:
        for en, eff in MENU_SPELLS:
            if en in d:
                lv = "初" if d[en] == 0 else str(d[en])
                w.writerow(["魔术师(辅助魔法)", ccn, en, eff, "-", lv])

# 主角团招式表 CSV
with open(os.path.join(OUT_DIR, "北欧女神2_主角团招式表.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["角色", "招式(中)", "招式(英)", "AP", "热量×段数", "合计热量", "效果", "附加特性", "用法备注"])
    for name, moves in [("阿莉夏／瓦尔基里", ALICIA_MOVES), ("蕾娜丝", LENNETH_MOVES),
                        ("赫尔", HRIST_MOVES), ("布拉姆斯", BRAHMS_MOVES), ("芙蕾", FREYA_MOVES)]:
        for cn, en, ap, spec, eff, extra, note in moves:
            w.writerow([name, cn, en, ap, spec, heat_total(spec), eff, extra, note])

print("done", os.path.getsize(out_html), "bytes,", len(D), "einherjar")
