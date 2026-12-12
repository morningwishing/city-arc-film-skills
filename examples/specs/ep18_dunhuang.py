# -*- coding: utf-8 -*-
"""EP18 Spec: 敦煌 · 丝路（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP18",
    "ep_cn_label": "第二季第18集",
    "slug": "dunhuang-opus55",
    "file_prefix": "dunhuang_opus55",
    "project_dir": "output/dunhuang-opus55",
    "city_display": "敦煌",
    "short_cn": "敦煌",
    "outro_cn": "敦 煌",
    "outro_en": "DUNHUANG",
    "cover_hook_cn": "一眼·丝路敦煌",
    "cover_hook_spaced": "一 眼 · 丝 路 敦 煌",
    "cover_01_sub": "一条圆弧 · 看尽 33 处大漠孤烟与飞天千年",
    "cover_title": "敦 煌",
    "cover_seal": "丝路",
    "cover_verse": "大漠孤烟鸣沙月  ·  千年丝路映飞天",
    "seed_base": 18000,
    "act2_titles": [
        ("大漠孤烟", 210, 255),
        ("飞天千年", 255, 292),
        ("皆绘丝路", 292, 383),
    ],
    "copy_scene_noun": "大漠奇观与丝路华章",
    "copy_highlight": "从鸣沙山晨曦沙脊、大漠丝路驼队、月牙泉飞鸟、夜光琉璃盏琥珀杏皮水，到晴空莫高窟九层楼与玉门关雅丹、夜幕月牙阁与超级镜子光热电站、莫高窟唐代营造图与青绿《丝路飞天山水卷》，最后停在破晓镜面的鸣沙山月牙泉对称倒影。",
    "douyin_title": "一眼故乡·第18集｜敦煌大漠丝路，20秒33镜能认出几处？",
    "douyin_tags": "#敦煌 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="鸣沙山脊 · 大漠晴空金弧", caption_en="MINGSHA DUNES · GOLDEN CREST", short_label="鸣沙山金色沙脊"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="丝绸古道 · 大漠驼队沙弧", caption_en="SILK ROAD · DESERT CAMEL CARAVAN", short_label="丝路大漠驼队"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="月牙泉湾 · 晨雾掠水飞鸟", caption_en="CRESCENT SPRING · OASIS BIRDS", short_label="月牙泉飞鸟"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="玉门关晨曦 · 汉长城金霞", caption_en="YUMEN PASS · HAN DESERT SUNRISE", short_label="玉门关朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="党河玉带 · 沙洲古拱碧水", caption_en="DANGHE RIVER · OASIS STONE ARCH", short_label="党河玉带桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="月牙泉阁 · 大漠星夜华灯", caption_en="CRESCENT PAVILION · DESERT NIGHT", short_label="月牙泉夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="敦煌杏皮茶 · 琥珀夜光盏", caption_en="APRICOT NECTAR · JADE GOBLET", short_label="敦煌琥珀杏皮水"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="莫高窟九层楼 · 丹崖重檐", caption_en="MOGAO GROTTOES · NINE-STORY HALL", short_label="莫高窟九层楼"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="沙州古城 · 丝路灯楼夜辉", caption_en="SHAZHOU TOWER · SILK ROAD NIGHT", short_label="沙州灯楼夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="阳关烽燧 · 汉唐古关晴空", caption_en="YANGGUAN PASS · ANCIENT BEACON", short_label="阳关烽燧"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="敦煌光热塔 · 超级镜阵夜明", caption_en="SOLAR TOWER · DESERT LIGHT RING", short_label="敦煌超级镜子电站"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="九层楼飞檐 · 唐风彩绘斗拱", caption_en="MOGAO EAVES · TANG DOUGONG", short_label="莫高窟唐风飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="敦煌古城 · 汉唐夯土拱门", caption_en="DUNHUANG FORTRESS · EARTHEN ARCH", short_label="敦煌古城门"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="雅丹魔鬼城 · 风蚀石拱晨光", caption_en="YARDANG LANDFORM · DESERT ARCH", short_label="敦煌雅丹地貌"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="大漠胡杨林 · 千年金秋圆冠", caption_en="DESERT POPLARS · GOLDEN CANOPY", short_label="大漠金色胡杨"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="祁连雪融 · 党河清泉奔流", caption_en="QILIAN MELTWATER · OASIS STREAM", short_label="党河雪融清泉"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="月牙泉畔 · 沙海古阁晴影", caption_en="YUEYA PAVILION · EMERALD OASIS", short_label="月牙阁晴昼"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="鸣沙晚照 · 琥珀沙丘风纹", caption_en="AMBER DUNES · WIND-CARVED RIDGE", short_label="鸣沙山风纹"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="莫高九层楼 · 唐代营造图", caption_en="MOGAO PAVILION · TANG ELEVATION", short_label="莫高窟营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="西出阳关 · 水墨烽燧卷", caption_en="YANGGUAN PASS · INK DESERT SCROLL", short_label="阳关水墨卷"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="白马古塔 · 沙洲晴空舍利", caption_en="WHITE HORSE STUPA · OASIS GROVE", short_label="敦煌白马塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="莫高窟崖壁 · 千年洞窟长廊", caption_en="MOGAO CLIFF · THOUSAND CAVES", short_label="莫高窟洞窟崖廊"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="敦煌大剧院 · 沙漠金波穹", caption_en="DUNHUANG THEATRE · GOLDEN WAVE", short_label="敦煌大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="党河廊桥 · 盛唐流光夜澜", caption_en="DANGHE BRIDGE · TANG NIGHT LIGHTS", short_label="党河廊桥夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="阳关渥洼池 · 戈壁碧绿洲", caption_en="WOWA OASIS · DESERT TURQUOISE", short_label="阳关渥洼绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="三危圣山 · 晴空丹霞云脊", caption_en="SANWEI MOUNTAIN · SUNLIT RIDGE", short_label="三危山晴空"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="敦煌印月 · 沙洲唐风月门", caption_en="DUNHUANG GARDEN · TANG MOON GATE", short_label="敦煌唐风月门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="千年丝路 · 青金石青花卷", caption_en="SILK ROAD SKYLINE · LAPIS SCROLL", short_label="丝路青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="敦煌壁画韵 · 青绿矿彩卷", caption_en="DUNHUANG MURAL · MINERAL SCROLL", short_label="敦煌青绿矿彩卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="敦煌胡杨 · 金秋宝塔晴光", caption_en="OASIS PAGODA · GOLDEN POPLARS", short_label="大漠胡杨宝塔"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="沙洲古驿 · 雕梁唐风门楼", caption_en="SHAZHOU POSTHOUSE · TANG GATE", short_label="沙洲古驿门楼"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.035, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面鸣沙山月牙泉"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Dunhuang Silk Road landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Dunhuang Mingsha Mountain silky sculpted golden sand dune ridge sweeping cleanly in a broad symmetric convex arc at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime distant photograph of a graceful Silk Road camel caravan walking peacefully along a smooth curving golden Dunhuang sand dune crest at X=50%, Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Dunhuang Crescent Spring turquoise desert oasis with graceful white birds gliding low in a gentle convex arc near Y=52% over mirror-still spring water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise panorama of Dunhuang Yumen Pass ancient Han-dynasty rammed-earth square desert fortress positioned compactly strictly below Y=52%, ENTIRE upper 48% pure pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Dunhuang Danghe River graceful white-stone Tang-style arched bridge spanning shimmering jade oasis water strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Dunhuang Crescent Spring traditional crimson upturned-eave pavilion warmly illuminated beside dark mirror spring water nestled between dark sand dunes, eaves strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a translucent green Jiuquan jade goblet brimming with glowing amber Dunhuang sweet apricot nectar tea and delicate rising mist, curved jade rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Dunhuang Mogao Grottoes iconic crimson nine-story timber cliffside pavilion tucked into ochre sandstone cliff strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Dunhuang Shazhou Night Market illuminated gilded Tang-dynasty wooden lantern tower glowing warmly in desert night, finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning landscape photograph of Dunhuang Yangguan ancient weathered earthen beacon tower perched on desert ridge strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night aerial photograph of Dunhuang 100MW Molten-Salt Solar Thermal Tower glowing brilliantly at center of concentric luminous mirror rings across dark Gobi desert, tower top strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Dunhuang Mogao Nine-Story Pavilion crimson-and-ochre Tang upturned wooden eaves and mineral-painted dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Dunhuang Ancient Desert City rammed-earth arched gatehouse and battlements bathed in bright golden morning sunlight strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime wide panorama of Dunhuang Yardang National Geopark wind-sculpted golden sandstone natural rock arch rising smoothly above desert floor at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Dunhuang desert oasis where a sweeping rounded brilliant-golden Euphrates poplar tree canopy reflects in turquoise water strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of crystal clear Qilian snow-melt stream cascading over rounded sandstone boulders into an emerald Dunhuang oasis pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning wide photograph of Dunhuang Crescent Spring classical Tang waterside pavilion mirrored cleanly in sparkling emerald oasis water ringed by golden dunes, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-afternoon aerial photograph of Dunhuang Mingsha sand dunes with intricate wind-rippled amber-gold curving dune crests and gentle sunlit mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-ochre architectural elevation drawing on bright warm ivory Xuan paper, entire Dunhuang Mogao Nine-Story Tang timber pavilion drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting ancient Dunhuang Yangguan beacon ridge and distant Silk Road camels painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Dunhuang ancient White Horse Buddhist Stupa rising cleanly at center above a sweeping rounded emerald oasis poplar grove under pure blue sky, dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny morning panoramic photograph of Dunhuang Mogao Grottoes golden sandstone cliff face dotted with historic arched cave entrances lining the lower half strictly below Y=50%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Dunhuang Grand Theatre gleaming sand-gold sweeping desert-wave curved roof cresting symmetrically at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Dunhuang Danghe River illuminated golden Tang-style multi-arch covered bridge mirrored cleanly across dark river waters, roof strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Dunhuang Yangguan Wowa Pool emerald oasis island surrounded by sparkling turquoise spring water and golden desert, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Dunhuang Sanwei Mountain sacred red-and-gold layered sandstone ridges bathed in luminous morning light positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Dunhuang oasis classical ochre-and-crimson Tang garden wall with central circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art lapis-lazuli cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Dunhuang Mogao Nine-Story Hall, Crescent Spring pavilion and camels painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Tang-dynasty Dunhuang mineral-pigment blue-green-and-ochre landscape scroll on warm pale-cream Xuan paper, sweeping malachite desert hills and flowing cloud ribbons painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of an ancient Silk Road oasis pagoda rising gracefully at center above a sweeping rounded golden Euphrates poplar tree canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Dunhuang Shazhou historic posthouse symmetrical rammed-earth and carved crimson-timber Tang gatehouse positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-oasis wide photograph of Dunhuang Mingsha golden sand dunes cradling glass-still emerald Crescent Spring and softly silhouetted Tang lakeside pavilion in pale rose-gold morning mist, symmetrically reflected, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 18001, "晴朗明媚的清晨航拍敦煌鸣沙山丝绸般金色沙脊，细腻金沙在微风中轻盈游走，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 18002, "晴昼远景航拍敦煌丝绸古道沙脊驼队：一列骆驼沿优雅弧形金色沙丘脊线平稳缓缓前行，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 18003, "清晨薄雾敦煌月牙泉翡翠绿洲实景：数只洁白水鸟展翅沿低空柔和弧线优雅滑翔掠水，泉面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 18004, "开阔远景航拍暖金色日出晨曦下的敦煌玉门关汉代夯土古关，金色薄雾丝带缓缓掠过戈壁，古关稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 18005, "开阔远景清晨敦煌党河白石拱桥，翡翠河水缓缓流淌泛起柔和波纹，古桥稳居下半屏，上半屏晴空绝对开阔纯净。平稳缓慢前推，无文字。"),
    "s06": (33, 18006, "深邃暗夜下的敦煌月牙泉与月牙阁实景电影镜头：朱红飞檐古阁暖金灯火通明倒映暗黑泉水，微澜轻漾，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 18007, "明朗暖白晨光微距特写：温润翡翠色酒泉夜光杯中琥珀晶莹的敦煌杏皮茶微澜轻荡，缕缕细腻甘醇清雾轻盈升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 18008, "明朗暖白晨光下的敦煌莫高窟九层楼实景镜头：丹崖朱红重檐古阁巍然位于下半屏，晨风薄雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 18009, "夜幕敦煌沙州灯楼鎏金燃灯实景电影镜头：深黑夜空下盛唐木构灯楼灯火辉煌，四周微光轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 18014, "晴朗白昼远景航拍敦煌雅丹风蚀金色石拱奇观，阳光照耀砂岩地貌，轻柔沙雾缓缓流动，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 18016, "明媚晴空下的敦煌祁连雪融清泉实景：晶莹清泉顺圆润砂岩倾泻入翡翠绿洲碧潭，水花轻溅，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 18018, "晴朗金色午后航拍敦煌鸣沙山琥珀风纹沙丘：阳光勾勒柔美波浪沙脊，细沙随微风轻扬，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 18032, "破晓粉金晨雾中的敦煌鸣沙山与月牙泉镜面绿洲电影长镜头：宁静粉米白天空下，薄雾在金色沙丘与月牙古阁间极轻柔飘散，镜面碧泉漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
