# -*- coding: utf-8 -*-
"""EP16 Spec: 洛阳 · 神都（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP16",
    "ep_cn_label": "第二季第16集",
    "slug": "luoyang-opus55",
    "file_prefix": "luoyang_opus55",
    "project_dir": "output/luoyang-opus55",
    "city_display": "洛阳",
    "short_cn": "洛阳",
    "outro_cn": "洛 阳",
    "outro_en": "LUOYANG",
    "cover_hook_cn": "一眼·神都洛阳",
    "cover_hook_spaced": "一 眼 · 神 都 洛 阳",
    "cover_01_sub": "一条圆弧 · 看尽 33 处十三朝都与牡丹伊阙",
    "cover_title": "洛 阳",
    "cover_seal": "神都",
    "cover_verse": "洛阳牡丹甲天下  ·  伊阙龙门映神都",
    "seed_base": 16000,
    "act2_titles": [
        ("十三朝都", 210, 255),
        ("牡丹伊阙", 255, 292),
        ("皆归神都", 292, 383),
    ],
    "copy_scene_noun": "盛唐气象与牡丹山水",
    "copy_highlight": "从老君山金顶晴岚云海、洛河牡丹白弧大桥、伊河白鹭、唐三彩琉璃盏牡丹茶汤，到晴空龙门石窟与白马寺齐云塔、夜幕应天门与明堂天堂、盛唐阙楼营造图与青绿《伊阙春晓山水卷》，最后停在破晓镜面的伊河龙门古桥对称倒影。",
    "douyin_title": "一眼故乡·第16集｜洛阳盛唐神都，20秒33镜能认出几处？",
    "douyin_tags": "#洛阳 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="老君山金顶 · 晴岚云海", caption_en="LAOJUN MOUNTAIN · GOLDEN CLOUDS", short_label="老君山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="洛河牡丹桥 · 碧波白弧", caption_en="LUOHE RIVER · PEONY ARCH BRIDGE", short_label="洛河牡丹桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="伊河龙门湾 · 晨雾白鹭", caption_en="YIHE RIVER · LONGMEN EGRETS", short_label="伊河龙门白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="白云山晨曦 · 伏牛金霞", caption_en="BAIYUN PEAK · GOLDEN SUNRISE", short_label="伏牛白云朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="洛浦古运河 · 石拱柳岸", caption_en="LUOPU CANAL · STONE ARCH BOAT", short_label="洛浦拱桥柳岸"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="洛邑古城 · 华灯水榭夜", caption_en="LUOYI ANCIENT CITY · NIGHT LANTERNS", short_label="洛邑古城夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="唐三彩琉璃盏 · 牡丹香茗", caption_en="TRICOLOR BOWL · PEONY BLOSSOM TEA", short_label="三彩牡丹香茗"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="隋唐应天门 · 盛唐双阙", caption_en="YINGTIAN GATE · IMPERIAL TANG HALL", short_label="应天门晴空"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="隋唐天堂 · 鎏金夜穹", caption_en="TANG PARADISE TOWER · GOLDEN NIGHT", short_label="天堂明堂夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="白马古寺 · 朱红大雄殿", caption_en="WHITE HORSE TEMPLE · ANCIENT HALL", short_label="白马寺"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="应天门广场 · 盛唐灯火夜", caption_en="YINGTIAN PLAZA · TANG NIGHT LIGHTS", short_label="应天门夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="神都飞檐 · 鎏金琉璃斗拱", caption_en="SHENDU EAVES · GLAZED DOUGONG", short_label="盛唐琉璃飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="丽景门瓮城 · 青砖古石拱", caption_en="LIJING GATE · ANCIENT MOAT ARCH", short_label="丽景门瓮城"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="老君山十里画屏 · 峰脊云海", caption_en="TEN-MILE GALLERY · GRANITE RIDGE", short_label="十里画屏"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="国色牡丹园 · 锦绣花海坡", caption_en="PEONY GARDEN · ROYAL BLOSSOM HILL", short_label="洛阳国色牡丹"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="龙潭大峡谷 · 红岩飞瀑", caption_en="LONGTAN GORGE · RED CLIFF FALLS", short_label="龙潭大峡谷瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="九州池瑶光殿 · 碧水重檐", caption_en="JIUZHOU POOL · IMPERIAL PAVILION", short_label="九州池瑶光殿"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="重渡沟秋岭 · 丹枫翠竹", caption_en="CHONGDUGOU · AUTUMN MAPLE RIDGE", short_label="重渡沟秋色"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="盛唐明堂 · 古建营造图", caption_en="TANG MINGTANG · INK ELEVATION", short_label="盛唐明堂营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="天津晓月 · 水墨石拱桥", caption_en="TIANJIN BRIDGE · INK WATERCOLOR", short_label="天津桥水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="白马寺 · 千年齐云古塔", caption_en="QIYUN PAGODA · EMERALD GROVE", short_label="白马寺齐云塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="龙门石窟 · 奉先寺石崖龛", caption_en="LONGMEN GROTTOES · SACRED CLIFF", short_label="龙门石窟奉先寺"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="洛阳博物馆 · 盛唐玉鼎穹", caption_en="LUOYANG MUSEUM · MODERN HALL", short_label="洛阳博物馆"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="龙门伊阙 · 夜色崖壁华灯", caption_en="LONGMEN CLIFFS · NIGHT REFLECTION", short_label="龙门夜游"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="小浪底黄河 · 碧水绿洲湾", caption_en="XIAOLANGDI · TURQUOISE RIVER BAY", short_label="黄河小浪底"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="鸡冠洞峰 · 晴岚奇石松云", caption_en="JIGUAN PEAKS · MORNING PINE CLOUDS", short_label="伏牛松云"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="牡丹雅苑 · 唐风月亮门", caption_en="PEONY GARDEN · TANG MOON GATE", short_label="神都唐风月门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="盛唐神都 · 青花长卷", caption_en="LUOYANG SKYLINE · COBALT SCROLL", short_label="神都青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="伊阙春晓 · 青绿山水卷", caption_en="YIQUE SPRING · JADE SCROLL", short_label="伊阙青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="文峰古塔 · 洛邑晴光", caption_en="WENFENG PAGODA · GOLDEN AUTUMN", short_label="文峰塔晴光"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="河洛老城 · 青砖雕檐门", caption_en="LUOYANG COURTYARD · CARVED EAVES", short_label="洛阳老城门楼"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.035, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面伊河龙门古桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Luoyang Henan landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Luoyang Laojun Mountain golden Taoist summit halls perched on granite ridge above radiant white sea of morning clouds, ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Luoyang Luohe River elegant white multi-arch Peony Bridge sweeping across sparkling turquoise river water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Luoyang Yihe River Longmen bay with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Luoyang Funiu Baiyun Mountain lush emerald ridge with delicate golden mist ribbon strictly below Y=52%, ENTIRE upper 48% pure pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Luoyang Luopu Canal graceful stone arch bridge and classical painted boat mirrored in calm emerald river water, bridge strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Luoyang Luoyi Ancient City illuminated crimson Tang-style waterside pavilions and glowing red lanterns mirrored in dark canal water, eaves strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a glossy Tang Sancai glazed porcelain teacup brimming with fragrant amber peony blossom tea and floating pink peony petals steaming gently, curved cup rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning symmetrical architectural photograph of Sui-Tang Luoyang Yingtian Gate grand crimson-and-ochre imperial double-tower gatehouse strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Luoyang Sui-Tang Paradise Tower (Tiantang) illuminated gilded octagonal circular Tang hall glowing warmly, centered finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Luoyang White Horse Temple majestic vermilion-and-gray-tile grand monastery hall strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Luoyang Yingtian Gate Plaza grand illuminated Tang palace pavilions and golden stone courtyard reflections, roofs strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Sui-Tang Luoyang imperial golden-and-emerald glazed upturned eaves and intricate crimson dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Luoyang Lijing Gate majestic gray-brick arched fortress gatehouse and double-eave watchtower mirrored in turquoise moat, roof strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Laojun Mountain Ten-Mile Painting Screen sculpted white granite peaks and emerald cliff pines curving above white clouds at Y=52%." + _DAY + _C,
    "s15": "Wide distant sunlit spring morning panorama of Luoyang Royal Peony Garden sweeping rounded lush hillside brimming with vibrant pink, coral and ivory tree peonies strictly in the lower half (Y=52%..95%), ENTIRE upper 48% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Luoyang Longtan Grand Canyon crystal white waterfall cascading over rounded crimson-sandstone cliff arch into an emerald pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Luoyang Jiuzhou Pool Yaoguang Pavilion graceful multi-tier Tang lakeside wooden hall mirrored cleanly in turquoise water, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Luoyang Chongdugou vibrant crimson maple and bamboo mountain ridge with light morning mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Sui-Tang Luoyang Mingtang circular imperial hall drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting ancient Luoyang Tianjin multi-arch stone bridge over calm Luohe River painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Luoyang White Horse Temple ancient tiered brick Qiyun Pagoda rising cleanly at center above a sweeping rounded emerald pine grove under pure blue sky, dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny morning landscape photograph of Luoyang Longmen Grottoes ancient limestone river cliff carved with monumental rounded Buddhist cliff niches positioned strictly in the lower half (Y=51%..100%) across calm turquoise Yihe River." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Luoyang Museum sweeping sculptural bronze-and-ivory Tang cauldron-inspired curved silhouette roof cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Luoyang Longmen Grottoes warmly illuminated limestone cliff alcoves and graceful stone river bridge mirrored across dark Yihe River, cliffs strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Luoyang Xiaolangdi Yellow River reservoir rounded lush green island surrounded by sparkling turquoise waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Luoyang Funiu Jiguan mountain granite peaks, ancient pines and sweeping white cloud sea positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Luoyang Tang-style crimson-and-whitewashed Peony Garden courtyard wall with central circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Luoyang Yingtian Gate, Paradise Tower and Longmen stone arch painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Yique twin hills and misty Yihe River painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Luoyang ancient octagonal Wenfeng Pagoda rising gracefully at center above a sweeping rounded golden autumn tree canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Luoyang Old City symmetrical gray-brick tiled courtyard gatehouse with carved upturned eaves and red lanterns positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-river wide photograph of Luoyang Yihe River Longmen arched stone bridge and softly silhouetted distant Xiangshan hills in pale rose-gold morning mist, symmetrically reflected in glass-still water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 16001, "晴朗明媚的清晨航拍洛阳老君山金顶与苍翠群峰，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 16002, "晴昼航拍洛阳洛河白色多拱牡丹大桥：优雅桥拱稳稳居中，下方碧蓝河面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 16003, "清晨薄雾洛阳伊河龙门湾实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，河面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 16004, "开阔远景航拍暖金色日出晨曦下的洛阳伏牛白云山翠岭，金色云雾丝带缓缓绕山流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 16005, "开阔远景清晨洛阳洛浦运河古石拱桥，古典游船缓缓穿桥而过推开柔和碧波，古桥稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 16006, "深邃暗夜下的洛阳洛邑古城实景电影镜头：朱红飞檐水榭与红灯笼倒映暗黑河面，水波微漾灯笼轻摇，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 16007, "明朗暖白晨光微距特写：精致唐三彩釉盏中琥珀清润的洛阳牡丹花茶微澜轻荡，粉嫩牡丹花瓣舒展，缕缕洁白茶烟袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 16008, "明朗暖白晨光下的洛阳隋唐应天门实景镜头：朱红宏阔盛唐双阙巍然居中位于下半屏，晨风微雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 16009, "夜幕洛阳隋唐天堂鎏金燃灯实景电影镜头：深黑夜空下八角金辉重檐高阁灯火辉煌，薄雾微光轻柔流动，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 16014, "晴朗白昼航拍洛阳老君山十里画屏洁白花岗岩峰脊与翠松，洁白云海在山谷间缓缓翻涌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 16016, "明媚晴空下的洛阳龙潭大峡谷飞瀑实景：晶莹洁白瀑布从圆润丹霞红崖倾泻入翡翠碧潭，水雾轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 16018, "晴朗金秋清晨航拍洛阳重渡沟漫山红叶彩林山脊：阳光照亮绚丽红枫与翠竹，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 16032, "破晓粉金晨雾中的洛阳伊河龙门石拱古桥镜面水景电影长镜头：宁静粉米白天空下，轻雾在多拱古桥与伊阙远山间极轻柔飘散，镜面河水漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
