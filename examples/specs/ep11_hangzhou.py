# -*- coding: utf-8 -*-
"""EP11 Spec: 杭州 · 钱塘（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP11",
    "ep_cn_label": "第二季第11集",
    "slug": "hangzhou-opus55",
    "file_prefix": "hangzhou_opus55",
    "project_dir": "output/hangzhou-opus55",
    "city_display": "杭州",
    "short_cn": "杭州",
    "outro_cn": "杭 州",
    "outro_en": "HANGZHOU",
    "cover_hook_cn": "一眼·钱塘杭州",
    "cover_hook_spaced": "一 眼 · 钱 塘 杭 州",
    "cover_01_sub": "一条圆弧 · 看尽 33 处淡妆浓抹与一湖风月",
    "cover_title": "杭 州",
    "cover_seal": "钱塘",
    "cover_verse": "淡妆浓抹西湖月  ·  一湖烟雨入江南",
    "seed_base": 11000,
    "act2_titles": [
        ("淡妆浓抹", 210, 255),
        ("一湖风月", 255, 292),
        ("皆归江南", 292, 383),
    ],
    "copy_scene_noun": "湖山诗画与钱塘风韵",
    "copy_highlight": "从西湖群山晴岚云海、之江白弧大桥、苏堤白鹭、明前青瓷西湖龙井，到晴空断桥与龙井茶园、夜幕雷峰塔与奥体大莲花、宋韵阁楼营造图与青绿《富春山居山水卷》，最后停在破晓镜面的西湖三潭印月与断桥倒影。",
    "douyin_title": "一眼故乡·第11集｜杭州西湖烟雨，20秒33镜能认出几处？",
    "douyin_tags": "#杭州 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="西湖群山 · 北高峰云海", caption_en="WEST LAKE PEAKS · MORNING CLOUDS", short_label="北高峰云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="钱塘江 · 复兴白弧大桥", caption_en="QIANTANG RIVER · WHITE ARCH BRIDGE", short_label="钱塘江白弧大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="西湖苏堤 · 荷塘白鹭", caption_en="SU CAUSEWAY · LOTUS EGRETS", short_label="西湖苏堤白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="宝石山晨曦 · 西子金霞", caption_en="BAOSHI HILL · WEST LAKE SUNRISE", short_label="宝石山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="西湖断桥 · 碧波画舫", caption_en="BROKEN BRIDGE · JADE LAKE BOAT", short_label="西湖断桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="京杭大运河 · 拱宸桥夜灯", caption_en="GONGCHEN BRIDGE · CANAL LIGHTS", short_label="拱宸桥夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="西湖龙井 · 明前青瓷盏", caption_en="LONGJING TEA · CELADON CUP", short_label="明前西湖龙井"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="吴山城隍阁 · 宋韵飞檐", caption_en="CHENGHUANG PAVILION · SONG EAVES", short_label="吴山城隍阁"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="南屏夕照 · 雷峰塔夜影", caption_en="LEIFENG PAGODA · GOLDEN NIGHT", short_label="雷峰塔夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="灵隐飞来峰 · 千年古刹", caption_en="LINGYIN TEMPLE · ANCIENT HALL", short_label="灵隐寺"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="钱江新城 · 奥体大莲花夜色", caption_en="LOTUS STADIUM · NIGHT SPLENDOR", short_label="奥体大莲花夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="六和塔飞檐 · 铜瓦斗拱", caption_en="LIUHE PAGODA · BRONZE EAVES", short_label="六和塔飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="玉带晴虹 · 西湖长桥拱", caption_en="YUDAN BRIDGE · WEST LAKE ARCH", short_label="西湖玉带桥"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="钱塘江大潮 · 一线银浪", caption_en="QIANTANG BORE · SILVER WAVE", short_label="钱塘江一线潮"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="梅家坞龙井 · 十里翠茶坡", caption_en="MEIJIAWU · EMERALD TEA TERRACE", short_label="梅家坞茶园"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="九溪烟树 · 叠石飞瀑", caption_en="NINE CREEKS · JADE WATERFALL", short_label="九溪烟树飞瀑"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="平湖秋月 · 湖心古水榭", caption_en="AUTUMN MOON · LAKESIDE PAVILION", short_label="平湖秋月水榭"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="富春江岸 · 秋枫翠岭", caption_en="FUCHUN RIVER · AUTUMN RIDGE", short_label="富春江秋色"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="宋韵楼阁 · 雷峰古建营造图", caption_en="SONG PAVILION · INK ELEVATION", short_label="宋韵楼阁营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="西湖拱桥 · 水墨画舫卷", caption_en="WEST LAKE ARCH · INK WATERCOLOR", short_label="西湖水墨拱桥"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="宝石山巅 · 保俶塔晴影", caption_en="BAOCHU PAGODA · EMERALD HILL", short_label="保俶塔晴影"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="良渚博物院 · 玉琮水庭", caption_en="LIANGZHU MUSEUM · JADE COURTYARD", short_label="良渚博物院"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="杭州大剧院 · 银月弯穹", caption_en="HANGZHOU THEATRE · SILVER CRESCENT", short_label="杭州大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="西湖三公园 · 夜色音乐喷泉", caption_en="WEST LAKE · NIGHT WATER FOUNTAIN", short_label="西湖音乐喷泉"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="西溪湿地 · 碧水芦花洲", caption_en="XIXI WETLAND · EMERALD MARSH", short_label="西溪湿地"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="千岛湖 · 晴岚碧岛群山", caption_en="QIANDAO LAKE · EMERALD ISLANDS", short_label="千岛湖碧岛"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="郭庄园林 · 临水月亮门", caption_en="GUOZHUANG GARDEN · MOON GATE", short_label="郭庄月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="临安古韵 · 青花长卷", caption_en="HANGZHOU SKYLINE · COBALT SCROLL", short_label="钱塘青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="富春山居 · 青绿山水卷", caption_en="FUCHUN MOUNTAINS · JADE SCROLL", short_label="富春青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="夕照山麓 · 雷峰塔晴光", caption_en="LEIFENG PAGODA · GOLDEN AUTUMN", short_label="雷峰塔晴光"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="河坊老街 · 宋韵雕檐门", caption_en="HEFANG STREET · CARVED GATE", short_label="清河坊雕檐"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面西湖断桥三潭"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Hangzhou landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Hangzhou West Lake emerald hills and North Peak ridge with radiant white sea of morning clouds billowing in lower valleys, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Hangzhou Qiantang River sleek white multi-arch bridge spanning gracefully across sparkling turquoise river water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Hangzhou West Lake Su Causeway lotus bay with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Hangzhou Baoshi Hill emerald ridge overlooking misty West Lake strictly below Y=52%, ENTIRE upper 48% pure pale-gold morning sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Hangzhou West Lake graceful white-stone single-arch Broken Bridge and painted wooden pleasure boat mirrored in calm jade water, bridge strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Hangzhou Grand Canal Gongchen ancient three-arch stone bridge illuminated in warm amber lights and red lanterns mirrored in dark canal water, bridge arch strictly below Y=48%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a pale Longquan celadon porcelain teacup brimming with bright jade-gold West Lake Longjing green tea and upright emerald tea buds steaming gently, curved cup rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Hangzhou Wushan Chenghuang Pavilion tiered Song-dynasty crimson-and-ochre upturned eaves atop wooded hill, roof strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Hangzhou Leifeng Pagoda illuminated octagonal gilded copper eaves glowing warmly above wooded shore, centered finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Hangzhou Lingyin Temple golden-ochre walls and grand sweeping upturned gray-tile halls nestled in emerald pines, roof strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Hangzhou Olympic Sports Centre glowing white-and-gold lotus-petal stadium dome reflected in dark Qiantang waterfront pool, dome strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Hangzhou Liuhe Pagoda ornate bronze-tiled upturned eaves and Song-style crimson dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Hangzhou West Lake Yudai single-arch white-stone bridge with classical pavilion mirrored cleanly in turquoise lotus lake, bridge strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Qiantang River legendary tidal bore silver-white foaming wave crest sweeping in a majestic convex arc across wide jade river waters at Y=52%." + _DAY + _C,
    "s15": "Wide distant sunlit spring morning aerial panorama of Hangzhou Meijiawu Longjing lush rounded emerald terraced tea hills sweeping smoothly in the lower half strictly below Y=51%, ENTIRE upper 49% pure pale warm-ivory morning sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Hangzhou Nine Creeks (Jiuxi) crystal white mountain stream waterfall cascading over rounded mossy boulders into a turquoise pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Hangzhou West Lake Autumn Moon Over Calm Lake classical lakeside pavilion mirrored cleanly in calm turquoise water, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Hangzhou Fuchun River emerald and crimson maple wooded mountain ridge with gentle morning mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Song-dynasty West Lake Leifeng Pagoda drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting West Lake arched stone bridge and wooden boat painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of slender Hangzhou Baochu Pagoda rising cleanly at center atop rounded emerald Baoshi Hill beside West Lake, hill dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunlit modern architectural photograph of Hangzhou Liangzhu Museum warm travertine horizontal pavilions reflected in calm jade courtyard pond positioned compactly strictly below Y=50%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Hangzhou Grand Theatre gleaming silver crescent-moon curved titanium dome reflected in bright water, dome cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Hangzhou West Lake luminous golden musical water fountain jets arcing in a broad parabola over dark lake waters, fountain arc strictly below Y=46%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Hangzhou Xixi National Wetland rounded lush emerald reed islands and shimmering turquoise waterways, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Hangzhou Qiandao Lake emerald pine islands and luminous morning mist positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Hangzhou Guozhuang Classical Garden whitewashed walls with circular lakeside moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Leifeng Pagoda, Broken Bridge and Three Pools stone lanterns painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Fuchun river hills and calm waters painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Hangzhou Leifeng Pagoda rising gracefully at center above a sweeping rounded golden autumn foliage canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Hangzhou Hefang Old Street symmetrical white-wall dark-tile Song-style wooden gatehouse positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-lake wide photograph of Hangzhou West Lake featuring the graceful white-stone Broken Bridge and Three Pools Mirroring the Moon stone lanterns silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still lake water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 11001, "晴朗明媚的清晨航拍杭州西湖群山北高峰，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 11002, "晴昼航拍杭州钱塘江白色多拱大桥：优雅桥拱稳稳居中，下方碧绿江面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 11003, "清晨薄雾杭州西湖苏堤荷塘实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，湖面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 11004, "开阔远景航拍暖金色日出晨曦下的杭州宝石山翠岭与西湖薄雾，金色云雾丝带缓缓流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 11005, "开阔远景清晨杭州西湖断桥单孔石拱，古典木质画舫缓缓划过碧绿湖面推开柔和波纹，古桥稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 11006, "深邃暗夜下的杭州大运河拱宸桥实景电影镜头：三孔石拱暖金灯火通明倒映暗黑运河水面，红灯笼轻摇，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 11007, "明朗暖白晨光微距特写：龙泉青瓷茶盏中碧绿清透的明前西湖龙井茶汤微澜轻荡，翠绿嫩芽舒展，缕缕洁白茶烟袅袅升腾，上方暖米白背景纯净。极平稳微距推进，无文字。"),
    "s08": (33, 11008, "明朗暖白晨光下的杭州吴山城隍阁实景：宋韵重檐飞阁端庄位于下半屏，晨风薄雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 11009, "夜幕杭州雷峰塔鎏金燃灯实景电影镜头：深黑夜空下八角金铜飞檐古塔灯火辉煌，四周薄雾微光轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 11014, "晴朗白昼航拍杭州钱塘江一线大潮：银白汹涌潮头沿宽阔弧线滚滚奔腾向前，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 11016, "明媚晴空下的杭州九溪烟树实景：晶莹洁白山泉飞瀑顺青苔圆石奔涌倾泻入翡翠碧潭，水雾轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 11018, "晴朗金秋清晨航拍杭州富春江红叶彩林山脊：阳光照亮绚丽红枫与苍翠山林，轻柔白雾在江谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 11032, "破晓粉金晨雾中的杭州西湖断桥与三潭印月镜面湖景电影长镜头：宁静粉米白天空下，轻雾在白石断桥与湖心石塔间极轻柔飘散，镜面湖水漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
