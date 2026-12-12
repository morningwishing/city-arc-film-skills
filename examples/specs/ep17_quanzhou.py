# -*- coding: utf-8 -*-
"""EP17 Spec: 泉州 · 刺桐（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP17",
    "ep_cn_label": "第二季第17集",
    "slug": "quanzhou-opus55",
    "file_prefix": "quanzhou_opus55",
    "project_dir": "output/quanzhou-opus55",
    "city_display": "泉州",
    "short_cn": "泉州",
    "outro_cn": "泉 州",
    "outro_en": "QUANZHOU · ZAYTON",
    "cover_hook_cn": "一眼·刺桐泉州",
    "cover_hook_spaced": "一 眼 · 刺 桐 泉 州",
    "cover_01_sub": "一条圆弧 · 看尽 33 处半城烟火与海丝刺桐",
    "cover_title": "泉 州",
    "cover_seal": "刺桐",
    "cover_verse": "半城烟火半城仙  ·  刺桐千年向海天",
    "seed_base": 17000,
    "act2_titles": [
        ("半城烟火", 210, 255),
        ("半城仙韵", 255, 292),
        ("皆起刺桐", 292, 383),
    ],
    "copy_scene_noun": "海丝遗韵与闽南烟火",
    "copy_highlight": "从清源山晴岚云海、泉州湾跨海大桥、洛阳桥红树林白鹭、德化白瓷安溪铁观音，到晴空闽南红砖燕尾脊与崇武古城、夜幕开元寺东西塔与关岳庙华灯、燕尾脊古建营造图与青绿《刺桐海丝山水卷》，最后停在破晓镜面的千年洛阳桥对称倒影。",
    "douyin_title": "一眼故乡·第17集｜泉州半城烟火，20秒33镜能认出几处？",
    "douyin_tags": "#泉州 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="清源山顶 · 晴岚云海", caption_en="QINGYUAN MOUNTAIN · CLOUD SEA", short_label="清源山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="泉州湾大桥 · 跨海白虹", caption_en="QUANZHOU BAY BRIDGE · SEA ARC", short_label="泉州湾跨海大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="洛阳江红树林 · 晨雾白鹭", caption_en="LUOYANG MANGROVE · SEA EGRETS", short_label="洛阳江白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="九日山晨曦 · 刺桐金霞", caption_en="JIURI HILL · GOLDEN SUNRISE", short_label="九日山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="安平五里桥 · 碧海古石拱", caption_en="ANPING BRIDGE · ANCIENT GRANITE", short_label="安平五里古桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="泉州西街 · 钟楼骑楼夜灯", caption_en="WEST STREET · BELL TOWER NIGHT", short_label="西街钟楼夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="德化羊脂白瓷 · 安溪铁观音", caption_en="DEHUA PORCELAIN · TIEGUANYIN TEA", short_label="德化白瓷铁观音"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="开元寺紫云殿 · 闽南飞檐", caption_en="KAIYUAN TEMPLE · MINNAN EAVES", short_label="开元寺大雄宝殿"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="开元寺 · 千年石塔夜华", caption_en="KAIYUAN PAGODA · GOLDEN NIGHT", short_label="开元寺古塔夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="天后宫妈祖庙 · 红瓦重檐", caption_en="TIANHOU PALACE · SEA GODDESS HALL", short_label="泉州天后宫"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="通淮关岳庙 · 鎏金夜灯", caption_en="GUANYUE TEMPLE · NIGHT LANTERNS", short_label="关岳庙夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="闽南红砖厝 · 剪瓷燕尾脊", caption_en="MINNAN SWALLOWTAIL · CERAMIC ROOF", short_label="闽南燕尾脊特写"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="清净寺古门 · 海丝花岗岩拱", caption_en="QINGJING MOSQUE · GRANITE ARCH", short_label="清净寺石拱门"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="石牛山岱仙脊 · 晴空云海", caption_en="SHINIU MOUNTAIN · SUNLIT CLOUDS", short_label="德化石牛山云海"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="刺桐古城 · 红花云冠古院", caption_en="ZAYTON ERYTHRINA · CRIMSON BLOSSOM", short_label="刺桐花古院"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="德化岱仙瀑布 · 白练翠崖", caption_en="DAIXIAN FALLS · EMERALD GORGE", short_label="德化岱仙瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="洛伽寺礁屿 · 海天佛国", caption_en="LUOJIA TEMPLE · SEA ISLAND SHRINE", short_label="石狮洛伽寺"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="安溪云岭 · 翠绿梯田茶山", caption_en="ANXI TEA HILLS · MORNING MIST", short_label="安溪茶山"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="闽南红砖大厝 · 古建营造图", caption_en="MINNAN MANSION · INK ELEVATION", short_label="闽南大厝营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="古港顺济桥 · 水墨石拱卷", caption_en="SHUNJI BRIDGE · INK WATERCOLOR", short_label="顺济桥水墨卷"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="万寿古塔 · 姑嫂塔海岬", caption_en="GUSAO PAGODA · COASTAL HILL", short_label="石狮姑嫂塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="崇武古城 · 花岗岩海防垣", caption_en="CHONGWU FORTRESS · GRANITE COAST", short_label="崇武古城"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="泉州大剧院 · 银白海浪穹", caption_en="QUANZHOU THEATRE · WHITE WAVE DOME", short_label="泉州大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="晋江大桥 · 海丝夜澜帆影", caption_en="JINJIANG BRIDGE · GOLDEN NIGHT", short_label="晋江大桥夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="泉州西湖 · 碧水刺桐阁岛", caption_en="QUANZHOU WEST LAKE · ISLAND BAY", short_label="泉州西湖绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="永宁黄金海岸 · 晴空岬湾", caption_en="YONGNING COAST · SUNLIT CAPE", short_label="永宁黄金海岸"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="梧林古村 · 红砖南洋月门", caption_en="WULIN VILLAGE · BRICK MOON GATE", short_label="梧林古村月门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="海丝刺桐 · 青花长卷", caption_en="ZAYTON HARBOR · COBALT SCROLL", short_label="刺桐青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="刺桐春晓 · 青绿海山卷", caption_en="QUANZHOU SPRING · JADE SCROLL", short_label="刺桐青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="开元镇国塔 · 晴光古榕", caption_en="ZHENGUO PAGODA · SUNLIT BANYAN", short_label="开元镇国塔"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="蟳埔蚵壳厝 · 燕尾红砖门", caption_en="XUNPU COURTYARD · OYSTER SHELL WALL", short_label="蟳埔蚵壳厝"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.035, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面千年洛阳桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Quanzhou Minnan landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Quanzhou Qingyuan Mountain lush emerald coastal granite peaks above billowing white sea of morning clouds, ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Quanzhou Bay Cross-Sea Bridge gleaming white curving viaduct and sleek towers sweeping across sparkling turquoise ocean water, bridge arc cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Quanzhou Luoyang River mangrove tidal flats with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still bay water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Quanzhou Jiuri Hill emerald pine ridge with golden mist ribbon strictly below Y=52%, ENTIRE upper 48% pure pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Quanzhou Anping Ancient Five-Li Granite Stone Bridge stretching gracefully across calm emerald lagoon with wooden fishing boat, bridge strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Quanzhou West Street illuminated vintage white Clock Tower and warm red lanterns along historic arcade mirrored in wet stone, tower strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of an exquisite translucent ivory-white Dehua Blanc-de-Chine porcelain gaiwan brimming with golden Anxi Tieguanyin oolong tea steaming softly, curved porcelain rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Quanzhou Kaiyuan Temple crimson brick grand hall with sweeping upturned Minnan swallowtail roof ridges strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Quanzhou Kaiyuan Temple illuminated octagonal carved-granite Song-dynasty pagoda glowing warmly in golden light, finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Quanzhou Tianhou Mazu Palace crimson terracotta swallowtail roofs and courtyard strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Quanzhou Tonghuai Guanyue Temple ornate gilded swallowtail eaves glowing vividly in amber incense light mirrored in dark stone courtyard, eaves strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Minnan red-brick heritage roof dramatic upturned colorful ceramic-mosaic swallowtail ridge cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Quanzhou Qingjing Mosque ancient Song-dynasty carved gray-granite pointed stone archway strictly below Y=49% under pure blue sky." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Dehua Shiniu Mountain sculpted emerald granite peaks rising cleanly above radiant white sea of clouds, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye spring morning panorama looking across Quanzhou red-brick swallowtail temple roofs where a rounded crimson-red Erythrina (Zayton coral tree) blossom canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Dehua Daixian crystal white waterfall cascading over wide rounded mossy granite cliff into an emerald pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning panoramic photograph of Quanzhou Shishi Luojia Temple red-and-gold seaside pavilions perched on rounded granite reef island surrounded by turquoise ocean waves, roofs strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny morning aerial photograph of Anxi lush emerald terraced oolong tea hills rolling in smooth rounded curves above gentle white valley mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-terracotta architectural elevation drawing on bright warm ivory Xuan paper, entire Minnan red-brick swallowtail heritage courtyard mansion drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Quanzhou ancient Shunji stone piers and sailing junk silhouette painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Quanzhou Shishi ancient granite Gusao Pagoda rising cleanly at center atop rounded emerald coastal hill under pure blue sky, hill dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny clear-morning aerial photograph of Chongwu Ancient Coastal City weathered granite fortress walls curving cleanly along a turquoise sea headland strictly below Y=50%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Quanzhou Grand Theatre gleaming white curving ocean-wave roof shells cresting symmetrically at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Quanzhou Jinjiang Bridge iconic glowing golden sail-arch pylon mirrored cleanly across dark shimmering estuary water, apex strictly below Y=46%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Quanzhou West Lake rounded lush emerald central island with Zayton pavilion surrounded by sparkling turquoise waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Quanzhou Yongning Golden Coast sunlit turquoise bay and gentle rocky cape positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Quanzhou Wulin Traditional Village warm red-brick Nanyang-Minnan courtyard wall with circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Quanzhou Kaiyuan twin stone pagodas, Luoyang granite bridge and Maritime Silk Road ship painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Qingyuan hills and misty Zayton sea bay painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Quanzhou Kaiyuan Zhenguo granite pagoda rising gracefully at center above a sweeping rounded emerald ancient banyan canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Quanzhou Xunpu Fishing Village symmetrical silver-white oyster-shell walls and crimson-brick swallowtail gatehouse positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-bay wide photograph of Quanzhou thousand-year Luoyang Granite Stone Bridge and delicate boat-shaped piers stretching gracefully across glass-still tidal bay in pale rose-gold morning mist, symmetrically reflected, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 17001, "晴朗明媚的清晨航拍泉州清源山苍翠花岗岩群峰，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 17002, "晴昼航拍泉州湾跨海白色大桥：优雅跨海弧线稳稳居中，下方湛蓝海面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 17003, "清晨薄雾泉州洛阳江红树林海湾实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，海湾漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 17004, "开阔远景航拍暖金色日出晨曦下的泉州九日山翠岭，金色云雾丝带缓缓绕山流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 17005, "开阔远景清晨泉州安平五里古石桥，木质小渔船缓缓划过翡翠般平静海湾推开柔和波纹，古桥稳居下半屏，上半屏晴空绝对开阔纯净。平稳缓慢前推，无文字。"),
    "s06": (33, 17006, "深邃暗夜下的泉州西街钟楼与骑楼实景电影镜头：暖金灯光与红灯笼交相辉映，薄雾微风轻拂，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 17007, "明朗暖白晨光微距特写：晶莹温润的德化羊脂白瓷盖碗中金黄清透的安溪铁观音茶汤微澜轻荡，缕缕洁白兰香茶烟袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 17008, "明朗暖白晨光下的泉州开元寺大雄宝殿实景：朱红闽南燕尾飞檐端庄位于下半屏，晨风微雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 17009, "夜幕泉州开元寺千年花岗岩石塔燃灯实景电影镜头：深黑夜空下八角石塔沐浴暖金华光，薄雾微光轻柔流动，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 17014, "晴朗白昼航拍泉州德化石牛山翠绿峰脊，洁白云海在山谷间缓缓翻涌流淌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 17016, "明媚晴空下的泉州德化岱仙瀑布实景：晶莹洁白瀑布从圆润青苔花岗岩崖倾泻入翡翠碧潭，水雾轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 17018, "晴朗清晨航拍泉州安溪翠绿梯田茶山：明媚阳光照亮层叠茶垄，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 17032, "破晓粉金晨雾中的泉州千年洛阳花岗岩古桥镜面海湾电影长镜头：宁静粉米白天空下，轻雾在古石桥墩与远岸间极轻柔飘散，镜面海湾漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
