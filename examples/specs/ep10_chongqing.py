# -*- coding: utf-8 -*-
"""EP10 Spec: 重庆 · 山城（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP10",
    "ep_cn_label": "第二季第10集",
    "slug": "chongqing-opus55",
    "file_prefix": "chongqing_opus55",
    "project_dir": "output/chongqing-opus55",
    "city_display": "重庆",
    "short_cn": "重庆",
    "outro_cn": "重 庆",
    "outro_en": "CHONGQING",
    "cover_hook_cn": "一眼·山城重庆",
    "cover_hook_spaced": "一 眼 · 山 城 重 庆",
    "cover_01_sub": "一条圆弧 · 看尽 33 处两江交汇与立体山城",
    "cover_title": "重 庆",
    "cover_seal": "山城",
    "cover_verse": "两江交汇千帆过  ·  立体山城入画来",
    "seed_base": 10000,
    "act2_titles": [
        ("两江交汇", 210, 255),
        ("立体江城", 255, 292),
        ("皆在雾都", 292, 383),
    ],
    "copy_scene_noun": "两江奇桥与魔幻烟火",
    "copy_highlight": "从巫峡神女峰晴岚云海、菜园坝白弧大桥、嘉陵江白鹭、沸腾九宫格红汤铜锅，到晴空李子坝轻轨与武隆天生三桥、夜幕洪崖洞与人民大礼堂、巴渝吊脚楼营造图与青绿《三峡春晓山水卷》，最后停在破晓镜面的朝天门两江大桥晨雾。",
    "douyin_title": "一眼故乡·第10集｜重庆两江山城，20秒33镜能认出几处？",
    "douyin_tags": "#重庆 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="巫峡神女峰 · 晴岚云海", caption_en="WU GORGE PEAKS · SUNLIT CLOUDS", short_label="巫峡晴岚云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="朝天门长江大桥 · 跨江飞虹", caption_en="CHAOTIANMEN BRIDGE · STEEL ARCH", short_label="朝天门长江大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="嘉陵江湾 · 晨雾江鸥", caption_en="JIALING RIVER · MORNING GULLS", short_label="嘉陵江晨鸥"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="南山一棵树 · 渝中金霞", caption_en="NANSHAN RIDGE · GOLDEN SUNRISE", short_label="南山渝中朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="李子坝江岸 · 单轨穿楼", caption_en="LIZIBA RAIL · MOUNTAIN RIVERFRONT", short_label="李子坝轻轨穿楼"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="洪崖洞 · 吊脚楼夜灯", caption_en="HONGYADONG · STILT HOUSE LIGHTS", short_label="洪崖洞夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="山城火锅 · 九宫格红汤", caption_en="CHONGQING HOTPOT · COPPER CAULDRON", short_label="九宫格老火锅"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="湖广会馆 · 鹅黄飞檐", caption_en="HUGUANG GUILD HALL · GOLDEN EAVES", short_label="湖广会馆"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="人民大礼堂 · 碧瓦夜穹", caption_en="GREAT HALL · EMERALD NIGHT DOME", short_label="人民大礼堂夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="磁器口古镇 · 巴渝青瓦", caption_en="CIQIKOU TOWN · BAYU EAVES", short_label="磁器口古镇"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="来福士江湾 · 两江流光", caption_en="RAFFLES WATERFRONT · NIGHT SAIL", short_label="朝天门来福士夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="大礼堂飞檐 · 孔雀蓝瓦", caption_en="PEACOCK GLAZED ROOF · DOUGONG", short_label="大礼堂碧瓦飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="东水门古城垣 · 江畔石拱", caption_en="DONGSHUIMEN GATE · STONE ARCH", short_label="东水门古城墙"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="武隆天生三桥 · 喀斯特天拱", caption_en="WULONG THREE BRIDGES · KARST ARCH", short_label="武隆天生三桥"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="缙云古寺 · 黄桷银杏冠", caption_en="JINYUN TEMPLE · GOLDEN CANOPY", short_label="缙云山古寺"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="四面山 · 望乡台飞瀑", caption_en="SIMIAN MOUNTAIN · RED CLIFF FALLS", short_label="望乡台瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="白帝城 · 瞿塘江心古阁", caption_en="BAIDI CITY · QUTANG PAVILION", short_label="白帝城托孤"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="巫山红叶 · 漫江彩林", caption_en="WUSHAN RED LEAVES · AUTUMN GORGE", short_label="巫山红叶"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="巴渝吊脚楼 · 古建营造图", caption_en="STILT PAVILION · INK ELEVATION", short_label="吊脚楼营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="十八梯石拱 · 水墨山城卷", caption_en="EIGHTEEN STEPS · INK STONE ARCH", short_label="十八梯水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="南山老君洞 · 翠峰宝塔", caption_en="LAOJUN PAVILION · EMERALD PEAK", short_label="南山宝塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="大足石刻 · 宝顶山佛崖", caption_en="DAZU ROCK CARVINGS · SACRED CLIFF", short_label="大足石刻"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="重庆大剧院 · 江北碧玉穹", caption_en="CHONGQING THEATRE · GLASS SHELL", short_label="重庆大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="千厮门大桥 · 嘉陵江夜影", caption_en="QIANSIMEN BRIDGE · NIGHT LIGHTS", short_label="千厮门大桥夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="长寿湖 · 翡翠岛屿湾", caption_en="CHANGSHOU LAKE · EMERALD ISLANDS", short_label="长寿湖绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="金佛山 · 晴空绝壁松云", caption_en="JINFO MOUNTAIN · SUNLIT CLOUDS", short_label="金佛山松云"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="龚滩古镇 · 青石月门院", caption_en="GONGTAN TOWN · STONE MOON GATE", short_label="龚滩古镇月门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="立体山城 · 青花长卷", caption_en="CHONGQING SKYLINE · COBALT SCROLL", short_label="山城青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="三峡春晓 · 青绿山水卷", caption_en="THREE GORGES · JADE SCROLL", short_label="三峡青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="文峰古塔 · 渝州晴晖", caption_en="WENFENG PAGODA · GOLDEN RIDGE", short_label="文峰塔晴晖"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="山城老巷 · 青砖雕檐门", caption_en="BAYU COURTYARD · CARVED GATE", short_label="山城青砖老门楼"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面两江汇流大桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Chongqing landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial morning panorama of Chongqing Wu Gorge Three Gorges lush emerald karst peaks with radiant white sea of morning clouds billowing in lower gorge, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Chongqing Chaotianmen Yangtze River Bridge monumental silver-white steel arch spanning cleanly across sparkling jade river water, bridge arch cresting at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Chongqing Jialing River emerald bay with graceful white river gulls gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Chongqing Nanshan emerald forest ridge overlooking misty Yuzhong peninsula strictly below Y=52%, ENTIRE upper 48% pure warm pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Chongqing Liziba scenic emerald mountainside riverfront where an elevated curved light-rail viaduct glides smoothly into a hillside building strictly below Y=51% under pure pale-azure sky." + _DAY + _C,
    "s06": "High-contrast night photograph of Chongqing Hongyadong tiered crimson-and-gold wooden stilt houses glowing warmly along dark Jialing River cliffside and reflected in river water, highest eaves strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a polished brass nine-grid Chongqing hotpot cauldron brimming with glossy crimson chili broth, star anise and gentle white steam rising softly, curved round brass rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Chongqing Huguang Guild Hall distinctive imperial ochre-yellow walls and sweeping gray-tile upturned roofs strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Chongqing Great Hall of the People illuminated peacock-green glazed circular dome and crimson colonnade glowing warmly, centered finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant morning photograph of Chongqing Ciqikou ancient riverside town terraced gray-tile Bayu roofs and stone steps positioned compactly strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night waterfront photograph of Chongqing Chaotianmen Raffles City curved glowing skybridge skyline mirrored in dark Yangtze-Jialing confluence, towers strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Chongqing Great Hall peacock-blue glazed upturned eaves and ornate crimson dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Chongqing Dongshuimen ancient stone city wall arch and watchtower overlooking shimmering river water, roofline strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime wide panorama of Chongqing Wulong Three Natural Bridges monumental limestone karst arch rising gracefully over emerald canyon mist, natural stone arch cresting at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Chongqing Jinyun Temple ancient gray-tiled roofs where a rounded golden ginkgo and banyan canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Chongqing Simian Mountain Wangxiangtai crystal white waterfall cascading over a wide rounded reddish-sandstone cliff into an emerald pool, cliff crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning panoramic photograph of Chongqing Baidi City ancient crimson-eave hilltop pavilions atop rounded emerald Kuimen island mirrored in turquoise Yangtze waters, roofs strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Wushan Three Gorges vibrant crimson autumn leaves blanketing rounded emerald river ridges with light white mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Bayu hillside stilt pavilion drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Chongqing ancient stepped stone arch gateway and riverside mist painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Chongqing Nanshan classical octagonal pagoda rising cleanly at center above a sweeping rounded emerald forest peak under pure blue sky, peak dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny sunlit morning photograph of Chongqing Dazu Rock Carvings ancient sandstone cliff niche sculptures framed cleanly in the lower half (Y=52%..100%) beneath pure unobstructed warm-ivory sky above Y=49%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Chongqing Grand Theatre gleaming jade-green faceted glass curved shell cresting symmetrically at X=50%, Y=52% beside river water." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Chongqing Qiansimen Cable-Stayed Bridge glowing golden bridge deck and curved amber reflections mirrored across dark Jialing River, top strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Chongqing Changshou Lake rounded lush emerald island archipelago surrounded by sparkling turquoise waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Chongqing Jinfo Mountain tableland granite cliffs, ancient pines and sweeping white cloud sea positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Gongtan Ancient Town classical gray-stone courtyard wall with central circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Chongqing Great Hall dome, steel arch bridge and stilt houses painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Three Gorges peaks and calm Yangtze waters painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Chongqing Wenfeng Ancient Pagoda rising gracefully at center above a sweeping rounded golden-green hillside canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of traditional Bayu courtyard symmetrical gray-brick tiled gatehouse with carved upturned eaves and red lanterns positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-river wide photograph of Chongqing Yangtze-Jialing confluence featuring a graceful single-arch river bridge and softly silhouetted riverside hills in pale rose-gold morning mist, symmetrically reflected in glass-still river water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 10001, "晴朗明媚的清晨航拍重庆巫峡苍翠群峰，洁白蓬松云海在峡谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢前推，无文字。"),
    "s02": (41, 10002, "晴昼航拍重庆朝天门长江大桥宏阔银白钢拱：桥拱稳稳居中，下方碧绿江面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 10003, "清晨薄雾重庆嘉陵江湾实景：成群洁白江鸥展翅沿低空柔和弧线优雅滑翔掠水，江面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 10004, "开阔远景航拍暖金色日出晨曦下的重庆南山翠岭与雾中半岛，金色云雾丝带缓缓流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 10005, "开阔远景清晨重庆李子坝翠绿江畔山坡：轻轨列车沿弧形高架平稳缓缓穿入山坡楼宇，江水微漾，上半屏晴空绝对开阔纯净。平稳缓慢前推，无文字。"),
    "s06": (33, 10006, "深邃暗夜下的重庆洪崖洞吊脚楼实景电影镜头：层叠朱红鎏金木构灯火通明倒映暗黑嘉陵江面，江波微漾，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 10007, "明朗暖白晨光微距特写：精致黄铜九宫格重庆老火锅中红亮滚烫汤底微微翻涌冒泡，缕缕洁白热气袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 10008, "明朗暖白晨光下的重庆湖广会馆实景：明黄封火山墙与青瓦飞檐端庄位于下半屏，晨风薄雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 10009, "夜幕重庆人民大礼堂燃灯实景电影镜头：深黑夜空下孔雀绿琉璃圆穹与朱红廊柱璀璨耀眼，微光薄雾轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 10014, "晴朗白昼航拍重庆武隆天生三桥喀斯特巨型石拱，轻柔白雾在苍翠峡谷间缓缓流动，上方晴空通透明亮。平稳缓慢前推，无文字。"),
    "s16": (33, 10016, "明媚晴空下的重庆四面山望乡台飞瀑实景：晶莹洁白瀑布从红岩圆崖倾泻入翡翠碧潭，水花四溅雾气轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 10018, "晴朗金秋清晨航拍重庆巫山漫山红叶彩林山脊：阳光照亮绚丽红叶与翠松，轻柔白雾在江谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 10032, "破晓粉金晨雾中的重庆两江汇流大桥镜面江景电影长镜头：宁静粉米白天空下，轻雾在跨江大桥与远山间极轻柔飘散，镜面江水漾起如呼吸般细腻微澜，完整对称倒映大桥。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
