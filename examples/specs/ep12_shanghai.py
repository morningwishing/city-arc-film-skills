# -*- coding: utf-8 -*-
"""EP12 Spec: 上海 · 沪上（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP12",
    "ep_cn_label": "第二季第12集",
    "slug": "shanghai-opus55",
    "file_prefix": "shanghai_opus55",
    "project_dir": "output/shanghai-opus55",
    "city_display": "上海",
    "short_cn": "上海",
    "outro_cn": "上 海",
    "outro_en": "SHANGHAI",
    "cover_hook_cn": "一眼·沪上上海",
    "cover_hook_spaced": "一 眼 · 沪 上 上 海",
    "cover_01_sub": "一条圆弧 · 看尽 33 处百年外滩与江海潮生",
    "cover_title": "上 海",
    "cover_seal": "沪上",
    "cover_verse": "百年外滩江潮阔  ·  浦江风华映东方",
    "seed_base": 12000,
    "act2_titles": [
        ("百年外滩", 210, 255),
        ("江海潮生", 255, 292),
        ("皆见东方", 292, 383),
    ],
    "copy_scene_noun": "百年风华与摩登江景",
    "copy_highlight": "从崇明东滩日出云海、卢浦大桥白钢巨拱、苏州河晨鸥、海派青花拉花咖啡，到晴空武康大楼与石库门、夜幕豫园九曲桥与陆家嘴浦江弯道、外滩百年建筑测绘图与青绿《浦江春晓山水卷》，最后停在破晓镜面的外滩万国建筑群倒影。",
    "douyin_title": "一眼故乡·第12集｜上海百年外滩，20秒33镜能认出几处？",
    "douyin_tags": "#上海 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="佘山之巅 · 晴岚云海", caption_en="SHESHAN HILL · MORNING CLOUDS", short_label="佘山晴岚云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="黄浦江 · 卢浦白钢巨拱", caption_en="LUPU BRIDGE · GIANT STEEL ARCH", short_label="卢浦大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="苏州河口 · 晨雾江鸥", caption_en="SUZHOU CREEK · MORNING GULLS", short_label="苏州河晨鸥"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="崇明东滩 · 东海金霞", caption_en="CHONGMING WETLAND · GOLDEN SUNRISE", short_label="崇明东滩朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="朱家角古镇 · 放生石拱桥", caption_en="ZHUJIAJIAO · FANGSHENG STONE BRIDGE", short_label="朱家角放生桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="豫园湖心亭 · 九曲夜灯", caption_en="YUYUAN GARDEN · NIGHT LANTERNS", short_label="豫园九曲桥夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="海派咖啡 · 青瓷拉花杯", caption_en="SHANGHAI LATTE · PORCELAIN CUP", short_label="海派拉花咖啡"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="武康大楼 · 红砖船头弧", caption_en="WUKANG MANSION · HISTORIC PROW", short_label="武康大楼"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="百年外滩 · 和平饭店夜色", caption_en="PEACE HOTEL · GOLDEN BUND NIGHT", short_label="和平饭店夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="外滩海关楼 · 百年钟塔", caption_en="CUSTOMS HOUSE · BUND CLOCK TOWER", short_label="外滩海关大楼"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="陆家嘴 · 黄浦江流光弯道", caption_en="LUJIAZUI · PUJIANG NIGHT SKYLINE", short_label="陆家嘴夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="静安古寺 · 鎏金铜瓦檐", caption_en="JING'AN TEMPLE · GOLDEN EAVES", short_label="静安寺金顶"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="外白渡桥 · 百年钢架双拱", caption_en="WAIBAIDU BRIDGE · HISTORIC TRUSS", short_label="外白渡桥"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="东海大桥 · 碧海长虹弧", caption_en="DONGHAI BRIDGE · SEA HORIZON ARC", short_label="东海跨海大桥"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="梧桐街区 · 百年银杏金冠", caption_en="PLANE TREE LANE · AUTUMN GINKGO", short_label="衡复梧桐金秋"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="辰山矿坑 · 悬崖飞瀑碧潭", caption_en="CHENSHAN QUARRY · CLIFF CASCADE", short_label="辰山矿坑瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="豫园玉玲珑 · 晴昼水榭", caption_en="YUYUAN PAVILION · SUNLIT POND", short_label="豫园湖心亭白昼"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="青西郊野 · 红杉水上林", caption_en="QINGXI PARK · CRIMSON CYPRESS", short_label="青西水上森林"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="外滩历史楼 · 建筑测绘图", caption_en="BUND HERITAGE · INK ELEVATION", short_label="外滩建筑测绘图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="石库门弄堂 · 水墨砖拱卷", caption_en="SHIKUMEN LANE · INK ARCHWAY", short_label="石库门水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="龙华古寺 · 千年龙华塔", caption_en="LONGHUA TEMPLE · ANCIENT PAGODA", short_label="龙华古塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="中华艺术宫 · 东方朱红斗拱", caption_en="CHINA ART MUSEUM · CRIMSON CROWN", short_label="中华艺术宫"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="上海大剧院 · 银白反曲穹顶", caption_en="SHANGHAI GRAND THEATRE · WHITE ARC", short_label="上海大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="外白渡桥 · 苏州河璀璨夜", caption_en="WAIBAIDU BRIDGE · NIGHT LIGHTS", short_label="外白渡桥夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="滴水湖 · 碧水圆岛帆影", caption_en="DISHUI LAKE · EMERALD ISLAND", short_label="滴水湖绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="淀山湖 · 晴空碧波彩虹桥", caption_en="DIANSHAN LAKE · SUNLIT HORIZON", short_label="淀山湖晴空"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="古猗园 · 粉墙翠竹月门", caption_en="GUYI GARDEN · BAMBOO MOON GATE", short_label="古猗园月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="魔都浦江 · 青花长卷", caption_en="SHANGHAI BUND · COBALT SCROLL", short_label="浦江青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="浦江春晓 · 青绿山水卷", caption_en="PUJIANG SPRING · JADE SCROLL", short_label="浦江青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="陆家嘴晴空 · 东方明珠塔", caption_en="ORIENTAL PEARL · SUNLIT SKYLINE", short_label="东方明珠晴空"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="新天地石库门 · 雕花券门", caption_en="XINTIANDI · SHIKUMEN ARCHWAY", short_label="新天地石库门"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面外滩万国建筑群"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Shanghai landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Shanghai Sheshan emerald wooded hill and white dome observatory cresting above gentle white morning mist clouds, hill ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Shanghai Lupu Bridge monumental gleaming white steel single-arch sweeping across sparkling Huangpu River water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Shanghai Suzhou Creek confluence with graceful white river gulls gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Shanghai Chongming Dongtan coastal wetland reed curve and gentle golden mist strictly below Y=52%, ENTIRE upper 48% pure pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Shanghai Zhujiajiao Water Town five-arch stone Fangsheng Bridge and wooden boat mirrored in calm emerald canal water, bridge strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Shanghai Yuyuan Garden illuminated upturned eaves of Huxinting Teahouse and zigzag bridge glowing in warm amber lanterns over dark pond, eaves strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a delicate Shanghai blue-and-white porcelain coffee cup brimming with velvety rosetta latte art steaming softly, curved porcelain rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Shanghai Wukang Mansion iconic terracotta-red curved ship-prow Renaissance facade positioned compactly strictly below Y=49% under pure blue sky." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Shanghai Bund Peace Hotel iconic emerald-green copper pyramid roof and illuminated heritage stone facade glowing in warm gold, spire strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Shanghai Bund historic granite Customs House classical facade and low clock tower silhouette strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night waterfront photograph of Shanghai Lujiazui curving Huangpu River waterfront and glowing skyscraper reflections mirrored in dark river water, skyline strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Shanghai Jing'an Temple gleaming golden gilded upturned copper eaves and crimson brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Shanghai historic Waibaidu steel truss twin-arch bridge spanning Suzhou Creek with clean water reflection, bridge trusses strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Shanghai Donghai Sea Bridge graceful S-curve viaduct sweeping across bright turquoise East China Sea waters, horizon bridge curve cresting at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Shanghai historic red-tile lane roofs where a rounded golden ginkgo and plane tree canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Shanghai Chenshan Botanical Garden quarry cliff crystal white waterfall plunging over rounded gray rock wall into a turquoise pool, cliff crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Shanghai Yuyuan Garden Huxinting classical waterside pavilion mirrored cleanly in sparkling turquoise pond water, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Shanghai Qingxi Country Park vibrant crimson bald cypress trees reflected across misty emerald waters, treetop dome cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art architectural ink-and-celadon elevation drawing on bright warm ivory Xuan paper, entire Shanghai Bund classical domed heritage building drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Shanghai classic Shikumen carved stone-arch lane entrance painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Shanghai ancient octagonal Longhua Pagoda rising cleanly at center above a sweeping rounded emerald temple garden canopy under pure blue sky, canopy cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunlit clear-morning architectural photograph of Shanghai China Art Museum iconic imperial-crimson stepped dougong crown pavilion positioned compactly strictly below Y=49% under pure pale-azure sky." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Shanghai Grand Theatre iconic sweeping white reverse-curved roof wing cresting symmetrically at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Shanghai Waibaidu Steel Bridge illuminated in warm amber and crimson-gold arcs mirrored cleanly across dark Suzhou Creek water, bridge strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Shanghai Dishui Lake rounded lush green central island surrounded by sparkling turquoise circular waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Shanghai Dianshan Lake tranquil turquoise bay and gentle rainbow bridge silhouette positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Shanghai Guyi Classical Garden whitewashed walls with circular bamboo moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Shanghai Bund classical buildings, Lupu steel arch and skyline painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Jiangnan river islands and gentle mists painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Shanghai Oriental Pearl Tower rising gracefully at center above a sweeping rounded emerald riverside park canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Shanghai Xintiandi symmetrical gray-and-red brick Shikumen courtyard townhouses with carved stone semicircular lintels strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-river wide photograph of Shanghai Huangpu River Bund heritage skyline and classical domed facades silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still river water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 12001, "晴朗明媚的清晨航拍上海佘山翠岭与山巅洁白穹顶，轻柔洁白云雾在山林间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 12002, "晴昼航拍上海黄浦江卢浦大桥洁白巨型钢拱：优雅大拱稳稳居中，下方碧蓝江面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 12003, "清晨薄雾上海苏州河口实景：成群洁白江鸥展翅沿低空柔和弧线优雅滑翔掠水，河面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 12004, "开阔远景航拍暖金色日出晨曦下的上海崇明东滩湿地，金色薄雾丝带轻柔流动，芦苇滩涂稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 12005, "开阔远景清晨上海朱家角古镇五孔青石放生桥，古典木船缓缓穿桥而过推开柔和碧波，古桥稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 12006, "深邃暗夜下的上海豫园湖心亭与九曲桥实景电影镜头：飞檐亭阁暖金灯火通明倒映暗黑池水，红灯笼轻摇，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 12007, "明朗暖白晨光微距特写：精致海派青花瓷杯中丝滑拿铁咖啡拉花微微泛光，缕缕洁白细腻香气热雾袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 12008, "明朗暖白晨光下的上海武康大楼实景镜头：红砖弧形船头经典建筑端庄位于下半屏，晨光柔和微风轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 12009, "夜幕上海外滩和平饭店燃灯实景电影镜头：深黑夜空下墨绿铜顶与古典石构建筑灯火辉煌，薄雾微光轻柔流动，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 12014, "晴朗白昼航拍上海东海跨海大桥：洁白跨海长虹优雅弧线横贯湛蓝东海，海波轻涌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 12016, "明媚晴空下的上海辰山矿坑花园飞瀑实景：晶莹洁白瀑布从圆润岩崖倾泻入翡翠碧潭，水花四溅雾气轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 12018, "晴朗金秋清晨航拍上海青西郊野公园水上红杉林：阳光照亮火红水杉倒映清澈碧波，轻柔白雾缓缓流动，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 12032, "破晓粉金晨雾中的上海外滩万国建筑群镜面江景电影长镜头：宁静粉米白天空下，轻雾在百年古典建筑轮廓与黄浦江间极轻柔飘散，镜面江水漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
