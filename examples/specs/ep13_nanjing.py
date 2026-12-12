# -*- coding: utf-8 -*-
"""EP13 Spec: 南京 · 金陵（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP13",
    "ep_cn_label": "第二季第13集",
    "slug": "nanjing-opus55",
    "file_prefix": "nanjing_opus55",
    "project_dir": "output/nanjing-opus55",
    "city_display": "南京",
    "short_cn": "南京",
    "outro_cn": "南 京",
    "outro_en": "NANJING · JINLING",
    "cover_hook_cn": "一眼·金陵南京",
    "cover_hook_spaced": "一 眼 · 金 陵 南 京",
    "cover_01_sub": "一条圆弧 · 看尽 33 处六朝烟水与梧桐钟山",
    "cover_title": "南 京",
    "cover_seal": "金陵",
    "cover_verse": "六朝烟水秦淮月  ·  钟山风雨映金陵",
    "seed_base": 13000,
    "act2_titles": [
        ("六朝烟水", 210, 255),
        ("梧桐钟山", 255, 292),
        ("皆映金陵", 292, 383),
    ],
    "copy_scene_noun": "六朝烟水与金陵风骨",
    "copy_highlight": "从紫金山钟山晴岚云海、南京眼双白弧大桥、玄武湖白鹭、秦淮青花桂花糖芋苗，到晴空美龄宫金色梧桐项链与牛首山佛顶宫、夜幕秦淮画舫与大报恩寺琉璃塔、明城墙古建营造图与青绿《钟山春晓山水卷》，最后停在破晓镜面的玄武湖台城明城墙倒影。",
    "douyin_title": "一眼故乡·第13集｜南京六朝金陵，20秒33镜能认出几处？",
    "douyin_tags": "#南京 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="紫金山钟山 · 晴岚云海", caption_en="PURPLE MOUNTAIN · MORNING CLOUDS", short_label="紫金山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="南京眼步行桥 · 双羽白弧", caption_en="NANJING EYE · TWIN WHITE ARCH", short_label="南京眼步行桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="玄武湖荷湾 · 晨雾白鹭", caption_en="XUANWU LAKE · LOTUS EGRETS", short_label="玄武湖白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="美龄宫秋晨 · 金色梧桐链", caption_en="MEILING PALACE · GOLDEN NECKLACE", short_label="美龄宫梧桐项链"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="外秦淮河 · 古城石拱画舫", caption_en="QINHUAI RIVER · STONE ARCH BOAT", short_label="秦淮河古拱画舫"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="夫子庙秦淮 · 桨声灯影夜", caption_en="CONFUCIUS TEMPLE · QINHUAI NIGHT", short_label="夫子庙秦淮夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="秦淮桂花汤 · 青花玉芋碗", caption_en="OSMANTHUS TARO · PORCELAIN BOWL", short_label="秦淮桂花糖芋苗"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="中山陵祭堂 · 宝蓝琉璃檐", caption_en="SUN YAT-SEN MAUSOLEUM · BLUE ROOF", short_label="中山陵"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="大报恩寺 · 琉璃宝塔夜辉", caption_en="PORCELAIN TOWER · GOLDEN NIGHT", short_label="大报恩寺琉璃塔"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="阅江楼 · 狮山朱红重檐", caption_en="YUEJIANG TOWER · CRIMSON EAVES", short_label="阅江楼"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="中华门瓮城 · 城墙夜明", caption_en="ZHONGHUA GATE · FORTRESS LIGHTS", short_label="中华门瓮城夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="朝天宫飞檐 · 鎏金琉璃瓦", caption_en="CHAOTIAN PALACE · GLAZED EAVES", short_label="朝天宫琉璃飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="明城墙中华门 · 青砖三重拱", caption_en="MING CITY WALL · TRIPLE ARCHES", short_label="中华门白昼"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="南京长江大桥 · 飞虹卧波", caption_en="YANGTZE BRIDGE · GRAND TRUSS", short_label="南京长江大桥"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="明孝陵神道 · 彩林银杏冠", caption_en="MING XIAOLING · AUTUMN CANOPY", short_label="明孝陵石象路"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="紫金山燕雀湖 · 叠泉碧水", caption_en="YANQUE LAKE · CASCADE ROCKS", short_label="紫金山叠泉"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="莫愁湖胜棋楼 · 碧水古阁", caption_en="MOCHOU LAKE · HERITAGE PAVILION", short_label="莫愁湖胜棋楼"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="栖霞山 · 丹枫满岭晴岚", caption_en="QIXIA MOUNTAIN · CRIMSON MAPLES", short_label="栖霞山红枫"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="鸡鸣古寺 · 营造测绘图", caption_en="JIMING TEMPLE · INK ELEVATION", short_label="鸡鸣寺营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="明城墙券门 · 水墨古砖拱", caption_en="CITY WALL ARCH · INK WATERCOLOR", short_label="明城墙水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="鸡笼山麓 · 鸡鸣寺药师塔", caption_en="JIMING TEMPLE · ANCIENT PAGODA", short_label="鸡鸣寺药师塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="南京博物院 · 辽代大殿穹", caption_en="NANJING MUSEUM · GRAND PAVILION", short_label="南京博物院"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="牛首山佛顶宫 · 鎏金莲花穹", caption_en="NIUSHOU PALACE · GOLDEN DOME", short_label="牛首山佛顶宫"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="玄武湖解放门 · 夜色城垣", caption_en="JIEFANG GATE · NIGHT REFLECTION", short_label="解放门夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="玄武湖五洲 · 碧水绿洲", caption_en="XUANWU ISLANDS · TURQUOISE BAY", short_label="玄武湖五洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="老山国家林 · 晴岚翠岭", caption_en="LAOSHAN FOREST · MORNING MIST", short_label="老山翠岭"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="瞻园雅苑 · 粉墙月亮门", caption_en="ZHANYUAN GARDEN · MOON GATE", short_label="瞻园月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="六朝金陵 · 青花长卷", caption_en="JINLING SKYLINE · COBALT SCROLL", short_label="金陵青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="钟山春晓 · 青绿山水卷", caption_en="ZHONGSHAN SPRING · JADE SCROLL", short_label="钟山青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="灵谷寺 · 无梁古塔金秋", caption_en="LINGGU PAGODA · GOLDEN AUTUMN", short_label="灵谷塔金秋"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="老门东 · 马头墙雕檐门", caption_en="LAOMENDONG · CARVED COURTYARD", short_label="老门东雕檐门"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面玄武湖明城墙"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Nanjing Jinling landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Nanjing Purple Mountain (Zhongshan) lush emerald pine ridge above billowing white morning clouds, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Nanjing Eye Pedestrian Bridge sleek twin white winged steel arches spanning gracefully across sparkling Yangtze River branch water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Nanjing Xuanwu Lake lotus bay with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Nanjing Meiling Palace turquoise-tiled villa encircled by a glowing golden autumn plane-tree necklace strictly below Y=52%, ENTIRE upper 48% pure pale-gold sunrise sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Nanjing Outer Qinhuai River ancient gray-brick city wall, single-arch stone bridge and painted wooden boat positioned strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Nanjing Confucius Temple Qinhuai River illuminated traditional eaves, twin dragon screen wall and glowing painted wooden boats mirrored in dark river water, roofs strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a blue-and-white porcelain bowl brimming with amber sweet Qinhuai osmanthus taro soup and floating golden osmanthus blossoms steaming gently, curved bowl rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning symmetrical architectural photograph of Nanjing Sun Yat-sen Mausoleum Memorial Hall sapphire-blue glazed double-eave roof atop sweeping white granite stairs strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Nanjing Grand Bao'en Temple illuminated luminous glass-and-gold modern Porcelain Pagoda glowing warmly above dark courtyard, spire strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Nanjing Yuejiang Tower majestic crimson-and-gold Ming-dynasty multi-eave pavilion atop verdant Lion Hill, roofline strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Nanjing Ming City Wall Zhonghua Gate fortress ramparts and triple stone archways warmly illuminated and reflected in dark moat water, walls strictly below Y=47%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Nanjing Chaotian Palace imperial golden-yellow glazed upturned eaves and vermilion dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Nanjing Ming City Wall Zhonghua Gate grand gray-brick arched barbican mirrored cleanly in turquoise moat water, rampart strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Nanjing Yangtze River Bridge historic double-deck steel truss span and iconic white twin bridgehead towers stretching across turquoise Yangtze water, bridge arc cresting at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Nanjing Ming Xiaoling Sacred Way where a rounded golden ginkgo and crimson maple canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Nanjing Purple Mountain cascading crystal white stream waterfall tumbling over rounded mossy granite boulders into emerald Yanque pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Nanjing Mochou Lake Shengqi Pavilion crimson-and-gray classical lakeside building mirrored cleanly in turquoise lotus lake, roof strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Nanjing Qixia Mountain vibrant crimson maple forest mountain ridge with light morning mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Nanjing Jiming Temple hall and pagoda drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Nanjing Ming City Wall arched brick gateway and weeping willows painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Nanjing Jiming Temple golden-ochre Medicine Buddha Pagoda rising cleanly at center atop rounded emerald wooded hill under pure blue sky, hill dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunlit clear-morning architectural photograph of Nanjing Museum grand traditional Liao-dynasty sweeping hipped dark-tile exhibition hall positioned compactly strictly below Y=49% under pure pale-azure sky." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Nanjing Niushou Mountain Usnisa Palace gleaming filigree golden-and-silver lotus dome cresting symmetrically at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Nanjing Xuanwu Lake Jiefang Gate ancient brick city wall softly illuminated in golden amber reflected across dark mirror lake, wall strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Nanjing Xuanwu Lake rounded lush emerald Five Islands surrounded by sparkling turquoise waters, island shoreline cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Nanjing Laoshan National Forest emerald mountain ridges and gentle white morning clouds positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Nanjing Zhanyuan Classical Garden whitewashed walls with circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Nanjing Ming City Wall, Jiming Pagoda and Yangtze Bridge painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Zhongshan peaks and misty Qinhuai waters painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Nanjing Linggu Pagoda rising gracefully at center above a sweeping rounded golden autumn tree canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Nanjing Laomendong historic quarter symmetrical gray-brick horse-head walls and carved wooden gatehouse positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-lake wide photograph of Nanjing Xuanwu Lake featuring the ancient gray-brick Ming City Wall and delicate arched stone bridge silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still lake water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 13001, "晴朗明媚的清晨航拍南京紫金山苍翠松岭，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 13002, "晴昼航拍南京眼洁白双羽钢拱步行桥：双拱弧线稳稳居中，下方碧蓝江面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 13003, "清晨薄雾南京玄武湖荷湾实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，湖面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 13004, "开阔远景航拍金秋晨曦下的南京美龄宫金色梧桐项链，金色薄雾丝带轻柔绕树冠流淌，建筑与彩林稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 13005, "开阔远景清晨南京外秦淮河古石拱桥与明城墙，画舫缓缓穿桥推开柔和碧波，古桥城墙稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 13006, "深邃暗夜下的南京夫子庙秦淮河实景电影镜头：飞檐古建暖金灯火通明，画舫轻漾暗黑河面，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 13007, "明朗暖白晨光微距特写：青花瓷碗中琥珀温润的秦淮桂花糖芋苗泛起微光，点点金黄桂花漂浮，缕缕洁白热气袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 13008, "明朗暖白晨光下的南京中山陵祭堂实景：宝蓝琉璃瓦重檐与洁白石阶端庄位于下半屏，晨风薄雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 13009, "夜幕南京大报恩寺琉璃塔燃灯实景电影镜头：深黑夜空下晶莹鎏金宝塔流光溢彩，薄雾微光轻柔流动，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 13014, "晴朗白昼航拍南京长江大桥：雄伟钢桁架桥身与洁白桥头堡横贯碧蓝长江，江水波光流动，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 13016, "明媚晴空下的南京紫金山溪谷叠泉实景：晶莹洁白山泉顺青苔圆石倾泻入翡翠碧潭，水花轻溅雾气轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 13018, "晴朗金秋清晨航拍南京栖霞山漫山红枫山脊：阳光照亮火红枫叶与苍翠松林，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 13032, "破晓粉金晨雾中的南京玄武湖与明城墙镜面湖景电影长镜头：宁静粉米白天空下，轻雾在青砖古垣与单孔石桥间极轻柔飘散，镜面湖水漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
