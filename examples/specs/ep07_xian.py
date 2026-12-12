# -*- coding: utf-8 -*-
"""EP07 Spec: 西安 · 长安（明亮白昼主调 + 圆弧上方弧形双语风景地名字幕）."""

META = {
    "ep_id": "EP07",
    "ep_cn_label": "第二季第7集",
    "slug": "xian-opus55",
    "file_prefix": "xian_opus55",
    "project_dir": "output/xian-opus55",
    "city_display": "西安",
    "short_cn": "西安",
    "outro_cn": "西 安",
    "outro_en": "XI'AN · CHANG'AN",
    "cover_hook_cn": "一眼·长安西安",
    "cover_hook_spaced": "一 眼 · 长 安 西 安",
    "cover_01_sub": "一条圆弧 · 看尽 33 处十三朝梦与盛唐长安",
    "cover_title": "西 安",
    "cover_seal": "长安",
    "cover_verse": "十三朝梦秦云阔  ·  钟鼓长明照长安",
    "seed_base": 7400,
    "act2_titles": [
        ("十三朝梦", 210, 255),
        ("钟鼓长明", 255, 292),
        ("皆是长安", 292, 383),
    ],
    "copy_scene_noun": "千年古迹与盛唐烟火",
    "copy_highlight": "从终南山晴岚云海、灞河长安白弧大桥、曲江池白鹭、晨光玉碗桂花稠酒，到晴空大雁塔、夜幕钟楼与大唐不夜城、古建营造图与青绿《终南春晓山水卷》，最后停在破晓镜面的明城墙护城河角楼。",
    "douyin_title": "一眼故乡·第7集｜长安十三朝梦，20秒33镜你能认出几处？",
    "douyin_tags": "#西安 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="秦岭终南山 · 晴岚云海", caption_en="ZHONGNAN MOUNTAINS · SUNLIT CLOUDS", short_label="终南山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="灞河大桥 · 长安塔影", caption_en="BAHE ARCH BRIDGE · CHANG'AN TOWER", short_label="灞河长安大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="曲江池畔 · 荷塘白鹭", caption_en="QUJIANG POOL · LOTUS EGRETS", short_label="曲江池白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="骊山晨曦 · 华清金霞", caption_en="MOUNT LI · HUAQING SUNRISE", short_label="骊山华清朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="西安城墙 · 护城河柳岸", caption_en="MING CITY WALL · WILLOW MOAT", short_label="明城墙护城河"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.22, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="西安城墙 · 永宁门夜灯", caption_en="YONGNING GATE · NIGHT LANTERNS", short_label="永宁门夜灯"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="长安稠酒 · 桂花玉碗", caption_en="CHANG'AN CHOUJIU · OSMANTHUS WINE", short_label="长安桂花稠酒"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.20, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="大明宫遗址 · 丹凤门阙", caption_en="DAMING PALACE · DANFENG GATE", short_label="大明宫丹凤门"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="西安钟楼 · 鎏金夜色", caption_en="XI'AN BELL TOWER · GOLDEN NIGHT", short_label="西安钟楼夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="西安鼓楼 · 重檐飞阙", caption_en="XI'AN DRUM TOWER · GLAZED EAVES", short_label="西安鼓楼"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="大唐不夜城 · 盛唐灯火", caption_en="GRAND TANG MALL · LANTERN PALACE", short_label="大唐不夜城"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="钟楼飞檐 · 琉璃斗拱", caption_en="BELL TOWER · GLAZED DOUGONG", short_label="钟楼琉璃飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="明城墙 · 长乐门瓮城", caption_en="CHANGLE GATE · FORTRESS MOAT", short_label="长乐门瓮城"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="西岳华山 · 苍龙岭脊", caption_en="MOUNT HUA · CANGLONG RIDGE", short_label="华山苍龙岭"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.12, hint=((0.36, 0.60), (0.04, 0.36)), caption_cn="古观音禅寺 · 千年银杏", caption_en="GUANYIN TEMPLE · ANCIENT GINKGO", short_label="古观音禅寺银杏"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="秦岭鲸鱼沟 · 飞瀑石崖", caption_en="QINLING GORGE · CASCADE CLIFF", short_label="秦岭鲸鱼沟瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.12, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="大唐芙蓉园 · 紫云楼影", caption_en="TANG PARADISE · ZIYUN PAVILION", short_label="大唐芙蓉园紫云楼"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="终南山 · 南五台秋色", caption_en="ZHONGNAN PEAKS · AUTUMN RIDGE", short_label="终南山南五台"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="西安钟楼 · 古建营造图", caption_en="BELL TOWER · TIMBER ELEVATION", short_label="西安钟楼营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="永宁城门 · 水墨石券拱", caption_en="YONGNING GATE · INK STONE ARCH", short_label="永宁门水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="荐福寺 · 小雁塔翠林", caption_en="JIANFU TEMPLE · ANCIENT PAGODA", short_label="荐福寺小雁塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="秦始皇陵 · 兵马俑军阵", caption_en="TERRACOTTA ARMY · IMPERIAL RANKS", short_label="兵马俑一号坑"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="长安乐 · 丝路银白穹顶", caption_en="CHANG'AN CLOUD · SILVER DOME", short_label="长安乐大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="大雁塔广场 · 夜色音乐喷泉", caption_en="DAYAN PAGODA · NIGHT FOUNTAIN", short_label="大雁塔喷泉夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="浐灞湿地 · 碧水白鹭洲", caption_en="CHANBA WETLAND · EGRET ISLAND", short_label="浐灞湿地白鹭"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.15, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="西岳华山 · 奇峰松云", caption_en="MOUNT HUA · PINE CLOUD PEAKS", short_label="华山奇峰松云"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="华清御苑 · 唐风月亮门", caption_en="HUAQING GARDEN · TANG MOON GATE", short_label="华清宫月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="长安古建 · 青花长卷", caption_en="CHANG'AN SKYLINE · COBALT SCROLL", short_label="长安青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="终南春晓 · 青绿山水卷", caption_en="ZHONGNAN SPRING · JADE SCROLL", short_label="终南青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="大慈恩寺 · 大雁塔晴光", caption_en="CI'EN TEMPLE · DAYAN PAGODA", short_label="大慈恩寺大雁塔"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="关中民居 · 高家大院飞檐", caption_en="GAO COURTYARD · CARVED EAVES", short_label="高家大院飞檐"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.22, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面城墙护城河角楼"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.22, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Photorealistic 16:9 widescreen cinema frame, unmistakable real Chinese Xi'an Chang'an landmark, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, pure uncluttered luminous pale-azure to warm-ivory clear sky across upper Y=0%..46% (NO dark sky, NO heavy clouds, NO branches blocking upper center), highest roof or ridge cleanly below Y=48%."
_DARK = " Pure uncluttered deep dark midnight-navy/black sky across upper Y=0%..44% (NO text, NO moon, NO clouds blocking upper center), highest roof or spire tip strictly staying below Y=45%."
_BRIGHT_PAPER = " Pure uncluttered luminous pale warm-ivory Xuan paper across upper Y=0%..46% (NO text, NO calligraphy, NO red seals, NO birds in upper band)."

PLATE_PROMPTS = {
    "s01": "Bright sunny clear-morning aerial panorama of Qinling Zhongnan Mountain lush emerald pine peaks and sunlit granite ridge with radiant white sea of morning clouds billowing across lower valleys, mountain ridge forming a sweeping symmetric convex arc at X=50%, Y=52%." + _DAY + _C,
    "s02": "Bright sunny daytime aerial drone photograph of Xi'an Bahe River sleek white curved arch bridge spanning across shimmering turquoise river water with distant Chang'an Tower silhouette on the horizon, white bridge deck sweeping in a clean convex arc across X=50%, Y=50%." + _C,
    "s03": "Poetic misty dawn view across Xi'an Qujiang Pool lotus lake and Tang-style waterside pavilion with weeping willows, a graceful flock of white egrets gliding low in a gentle convex arc across X=50%, Y=50% over mirror-still water." + _C,
    "s04": "Wide distant panoramic golden-sunrise aerial photograph of Mount Li (Lishan) gentle emerald ridge and Tang-style Huaqing Palace pavilions nestled compactly in the lower half of the frame strictly below Y=52%, warm golden mist ribbon curving across the ridge, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered warm pale-gold sunrise sky with ZERO mountain peaks or trees." + _C,
    "s05": "Wide distant panoramic morning photograph of Xi'an Ming Ancient City Wall gray-brick ramparts curving gently beside an emerald moat river, low stone arch bridge and wooden boat ALL positioned compactly in the lower half strictly below Y=52%, ENTIRE upper 48% (Y=0%..48%) is 100% pure open luminous pale-azure morning sky with ZERO tall willow branches or trees rising into the upper half." + _C,
    "s06": "Dramatic high-contrast night photography of Xi'an Ancient City Wall Yongningmen illuminated semicircular stone gate archway and hanging warm red Tang lanterns mirrored in wet stone courtyard, stone arch cresting at X=50%, Y=50%, pure pitch-black midnight sky across upper Y=0%..45%." + _C,
    "s07": "High-key luminous sunlit morning macro-close photograph of a handcrafted celadon-and-gilt porcelain bowl brimming with warm golden-ivory Chang'an sweet osmanthus rice wine (Guihua Choujiu) and floating tiny golden osmanthus blossoms steaming gently, smooth curved celadon bowl rim forming a crisp symmetric convex arc across X=50%, Y=52%, upper Y=0%..47% pure uncluttered luminous pale warm-cream sunlit morning studio backdrop, ZERO text." + _C,
    "s08": "Crisp high-key morning symmetrical architectural photograph of Xi'an Daming Palace Danfeng Gate grand Tang-dynasty crimson-and-ochre timber gatehouse with sweeping dark hipped roof atop wide stone terrace, roof cresting at X=50%, Y=50% under pure uncluttered warm-ivory morning sky across Y=0%..45%." + _C,
    "s09": "Symmetrical wide night architectural photograph of Xi'an Bell Tower illuminated in radiant imperial gold and emerald glazed triple eaves atop its grand square gray-brick arched pedestal, centered symmetrically with finial strictly below Y=44%." + _DARK + _C,
    "s10": "Wide distant plaza panoramic morning photograph of Xi'an Drum Tower bathed in warm sunlight, entire crimson-and-emerald double-eave Drum Tower and gray-brick terrace positioned compactly in the lower half of the frame with highest finial strictly below Y=49%, ENTIRE upper 50% (Y=0%..50%) is 100% completely empty luminous pale-azure morning sky." + _C,
    "s11": "Symmetrical wide night architectural photograph of Xi'an Grand Tang Ever-Bright City (Datang Everbright City) majestic illuminated Tang palace pavilions, glowing amber lantern avenues and sweeping gilded eaves mirrored in polished dark plaza stone, roof tips below Y=45%." + _DARK + _C,
    "s12": "Bright sunlit clear-morning symmetrical architectural close-up of Xi'an Bell Tower emerald-green and imperial-gold glazed upturned eaves and intricate crimson-and-jade dougong timber brackets forming a clean convex curve cresting at X=50%, Y=52%, roof tip strictly below Y=47%." + _DAY + _C,
    "s13": "Bright sunny clear-morning symmetrical photograph of Xi'an Ming City Wall Changlemen majestic gray-brick semicircular gate arch and double-eave watchtower bathed in morning sun and mirrored cleanly in sparkling turquoise moat water, roof strictly below Y=47%." + _DAY + _C,
    "s14": "Bright sunny daytime aerial photograph of Mount Hua Canglong Ridge gleaming white granite dragon-back stone crest and emerald cliff pines curving gracefully across a radiant white sea of clouds, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Xi'an Guanyin Zen Temple ancient gray-tiled courtyard roofs where a rounded 1400-year golden ginkgo tree canopy nestles low and compactly strictly in the lower half of the frame (Y=52%..92%), golden tree dome cresting cleanly at X=50%, Y=53%, ENTIRE upper half (Y=0%..50%) is 100% completely empty pale warm-cream sunlit morning haze sky with ZERO branches or foliage." + _C,
    "s16": "Bright sunlit daytime photograph of Qinling Jingyugou mountain waterfall cascading in sparkling white crystal torrents over a wide rounded mossy granite cliff and stone arch into an emerald pool, rounded waterfall crest sweeping cleanly across X=50%, Y=52% under luminous misty-white morning sky." + _DAY + _C,
    "s17": "Bright sunny clear-morning symmetrical wide photograph of Xi'an Tang Paradise Ziyun Tower grand crimson-and-gold multi-tier Tang wooden palace pavilion on a lush green lakeside island mirrored cleanly in sparkling turquoise lake water, roof apex strictly below Y=47%." + _DAY + _C,
    "s18": "Bright sunlit golden-autumn daytime aerial photograph of Qinling Zhongnan Mountain Nanwutai vibrant crimson maple and golden pine mountain ridge with light sunlit mist in lower valleys, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese architectural ink-and-celadon-wash elevation drawing on bright warm ivory Xuan paper, entire Xi'an Bell Tower drawing positioned compactly and delicately in the lower half (Y=51%..92%) with roof finial strictly below Y=50%, ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched warm ivory Xuan paper, ZERO text, ZERO numbers, ZERO seals." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor landscape illustration on bright warm cream Xuan paper depicting Xi'an Ming Ancient City Wall semicircular stone gate archway and curving battlements with willow branches and distant flying birds beneath the arch, arch cresting cleanly at X=50%, Y=52%, ZERO text, ZERO seals." + _BRIGHT_PAPER,
    "s21": "Bright sunny clear-morning landscape photograph of ancient Tang-dynasty Small Wild Goose Pagoda rising cleanly at center atop a sweeping rounded emerald-green wooded park hill beside shimmering lake water under crisp pale-azure morning sky, lush green hill dome cresting smoothly at X=50%, Y=52%." + _DAY + _C,
    "s22": "High-key luminous museum fine-art wide photograph of ancient Qin Terracotta Warriors standing in neat grand ranks arranged along a gentle convex earthen formation strictly in the lower half of the frame (Y=53%..100%), while the ENTIRE upper half (Y=0%..49%) transitions smoothly into a 100% pure uncluttered bright warm-ivory museum skylight mist backdrop with ZERO ceiling trusses, ZERO steel beams, ZERO roof grids, ZERO text." + _C,
    "s23": "Bright sunny blue-sky morning architectural photograph of Xi'an Chang'an Cloud Grand Theatre gleaming silver-white curved shell dome roof cresting symmetrically at X=50%, Y=52% under pure uncluttered pale-azure morning sky across Y=0%..46%." + _DAY + _C,
    "s24": "Night wide architectural photograph of Xi'an Giant Wild Goose Pagoda North Square luminous golden musical water fountain jets arcing in a broad symmetrical parabola in front of softly lit Tang pavilions, highest fountain arc strictly below Y=44%." + _DARK + _C,
    "s25": "Bright sunny clear-morning aerial photograph of Xi'an Chanba National Wetland rounded lush green island and shimmering turquoise river bay with white egrets gliding low over water, rounded island shoreline cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key luminous morning panorama of Mount Hua granite cliffs, ancient pines and sweeping white sea of clouds positioned compactly in the lower half of the frame with highest peak strictly below Y=50%, ENTIRE upper 50% (Y=0%..50%) is 100% pure blank pale warm-cream morning sky." + _BRIGHT_PAPER + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Xi'an Huaqing Palace crimson-and-whitewashed Tang garden walls with central circular moon-gate positioned compactly in the lower half with all roofs and low bamboo strictly below Y=51%, ENTIRE upper 49% (Y=0%..49%) is 100% pure blank warm-ivory morning sky with ZERO tall willow branches." + _BRIGHT_PAPER + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Xi'an Bell Tower, City Wall and Dayan Pagoda reflection painted compactly in the lower half (Y=51%..93%) with highest roof strictly below Y=50%, ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched warm Xuan paper, ZERO text, ZERO seals." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Zhongnan mountains and misty Wei River painted strictly across the lower half (Y=52%..96%) with every mountain peak strictly below Y=50%, ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched warm Xuan paper, ZERO text, ZERO seals." + _BRIGHT_PAPER,
    "s30": "Bright sunny golden-morning photograph of Xi'an Giant Wild Goose Pagoda (Dayan Pagoda) rising gracefully at center above a sweeping rounded golden-green autumn ginkgo tree canopy and crimson temple eaves under pure clean pale-azure morning sky, tree canopy dome cresting smoothly at X=50%, Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Xi'an Guanzhong Gao Family Courtyard symmetrical gray-brick arched gatehouse, carved upturned tiled eaves and red lanterns positioned compactly in the lower half with highest roof ridge strictly below Y=50%, ENTIRE upper 50% (Y=0%..50%) is 100% completely empty luminous pale-azure morning sky." + _C,
    "s32": "Serene pastel-dawn mirror-lake photograph of Xi'an Ming Ancient City Wall moat featuring an elegant white-stone single-arch bridge and classical gray-brick corner watchtower silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still water." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 7201, "晴朗明媚的清晨航拍秦岭终南山苍翠群峰，阳光洒在洁白蓬松的云海之上缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推镜头，山脊弧顶居中稳定，电影实景质感，无文字。"),
    "s02": (41, 7002, "晴昼航拍西安灞河白色弧形长安大桥：大桥稳稳横贯画面中线，下方碧绿河面波光粼粼流动，桥面车辆平稳行驶，远处长安塔轮廓清晰。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 7003, "清晨薄雾西安曲江池镜面湖水实景：成群洁白白鹭展翅沿柔和水平弧线优雅滑翔掠水，水面漾起细腻涟漪，唐风古亭与垂柳间薄雾轻流。平稳缓慢推镜，无文字。"),
    "s04": (33, 7404, "开阔远景航拍暖金色日出晨曦下的骊山翠岭与华清宫飞檐：山岭平稳位于画面下半部，金色云雾丝带缓缓绕山流淌，上半屏暖金晴空保持绝对纯净留白。极稳重缓慢前推，无文字。"),
    "s05": (33, 7405, "开阔中远景清晨西安明城墙与护城河翡翠弧湾：青砖城垣与小石桥位于画面下半部，碧波轻柔流淌，古韵木船缓缓划过石拱桥下推开柔和波纹，上半屏晴空保持绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 7006, "深邃暗夜下的西安明城墙永宁门实景电影镜头：半圆青砖城门券洞内暖金灯火通明，红灯笼随微风轻摇，薄雾缓缓掠过城门。极稳重缓慢正推，上方夜空保持绝对纯黑洁净，无文字。"),
    "s07": (33, 7207, "明朗暖白晨光微距特写：青瓷鎏金玉碗内金白温润的长安桂花稠酒泛起细腻微澜，点点金黄桂花漂浮，缕缕洁白细腻轻烟袅袅升腾，上方暖米白晴空背景纯净柔和。极平稳微距缓慢推进，无文字。"),
    "s08": (33, 7008, "明朗暖白晨光下的西安大明宫丹凤门实景镜头：朱红木构宏阔唐风宫门与宽阔石台巍然居中，晨风轻拂微雾流动，光影通透柔和。平稳缓慢推镜，上方暖白晴空纯净，无文字。"),
    "s09": (33, 7009, "夜幕西安钟楼鎏金燃灯实景电影镜头：深黑夜空下翠绿鎏金三重飞檐与青砖券台灯火辉煌，四周微光与薄雾轻柔流动。极稳重缓慢正推，上方纯黑夜空保持绝对洁净，无文字。"),
    "s14": (33, 7214, "晴朗白昼航拍西岳华山苍龙岭实景：阳光照耀洁白花岗岩龙脊山道与翠松，洁白云海在山谷间缓缓流动翻涌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 7216, "明媚晴空下的秦岭鲸鱼沟银瀑实景：晶莹洁白飞瀑从圆润青苔石崖与石拱下奔涌倾泻入翡翠碧潭，水花四溅雾气轻扬，上方明亮雾白天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 7218, "晴朗金秋清晨航拍终南山南五台红叶山脊：明媚阳光照亮漫山红枫与苍翠松林，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 7032, "破晓粉金晨雾中的西安明城墙护城河与角楼镜面水景电影长镜头：宁静粉米白天空下，薄雾在青砖城墙角楼与白石单孔拱桥间极轻柔飘散，镜面河水漾起如呼吸般细腻微澜，完整对称倒映拱桥角楼。极慢克制平稳推镜，上方粉米白天空保持绝对洁净无黑团杂物，无文字。"),
}
