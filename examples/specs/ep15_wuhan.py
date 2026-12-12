# -*- coding: utf-8 -*-
"""EP15 Spec: 武汉 · 江城（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP15",
    "ep_cn_label": "第二季第15集",
    "slug": "wuhan-opus55",
    "file_prefix": "wuhan_opus55",
    "project_dir": "output/wuhan-opus55",
    "city_display": "武汉",
    "short_cn": "武汉",
    "outro_cn": "武 汉",
    "outro_en": "WUHAN",
    "cover_hook_cn": "一眼·江城武汉",
    "cover_hook_spaced": "一 眼 · 江 城 武 汉",
    "cover_01_sub": "一条圆弧 · 看尽 33 处大江大湖与楚风汉韵",
    "cover_title": "武 汉",
    "cover_seal": "江城",
    "cover_verse": "黄鹤白云千载悠  ·  大江东去映江城",
    "seed_base": 15000,
    "act2_titles": [
        ("大江大湖", 210, 255),
        ("楚风汉韵", 255, 292),
        ("皆向东流", 292, 383),
    ],
    "copy_scene_noun": "大江大湖与荆楚风韵",
    "copy_highlight": "从木兰山晴岚云海、晴川桥白虹跨江、东湖凌波门白鹭、青瓷钵排骨莲藕汤，到晴空武大樱花与曾侯乙编钟、夜幕黄鹤楼与鹦鹉洲长江大桥、楚风楼阁营造图与青绿《东湖春晓山水卷》，最后停在破晓镜面的东湖磨山与古石拱桥倒影。",
    "douyin_title": "一眼故乡·第15集｜武汉大江黄鹤，20秒33镜能认出几处？",
    "douyin_tags": "#武汉 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="木兰山顶 · 晴岚云海", caption_en="MULAN MOUNTAIN · MORNING CLOUDS", short_label="木兰山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="晴川彩虹桥 · 汉江飞虹", caption_en="QINGCHUAN BRIDGE · HANJIANG ARCH", short_label="晴川彩虹桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="东湖凌波门 · 晨雾白鹭", caption_en="EAST LAKE · LINGBOMEN EGRETS", short_label="东湖凌波门白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="磨山楚天台 · 东湖金霞", caption_en="MOSHAN RIDGE · EAST LAKE SUNRISE", short_label="磨山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="东湖绿道 · 碧水拱桥画舫", caption_en="EAST LAKE GREENWAY · ARCH BOAT", short_label="东湖碧波拱桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="汉口江滩 · 知音号夜灯", caption_en="ZHIYIN STEAMSHIP · YANGTZE NIGHT", short_label="知音号夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="洪湖莲藕汤 · 荆楚青瓷钵", caption_en="LOTUS ROOT SOUP · CELADON BOWL", short_label="排骨莲藕汤"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="龟山晴川阁 · 朱红楚韵", caption_en="QINGCHUAN PAVILION · CRIMSON EAVES", short_label="晴川阁"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="蛇山黄鹤楼 · 鎏金夜辉", caption_en="YELLOW CRANE TOWER · GOLDEN NIGHT", short_label="黄鹤楼夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="磨山楚城门 · 战国雄垣", caption_en="CHU CITY GATE · ANCIENT RAMPART", short_label="磨山楚城门"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="鹦鹉洲大桥 · 橘红夜缆", caption_en="YINGWUZHOU BRIDGE · NIGHT LIGHTS", short_label="鹦鹉洲大桥夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="黄鹤楼飞檐 · 金瓦斗拱", caption_en="YELLOW CRANE · GOLDEN ROOF EAVES", short_label="黄鹤楼金瓦飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="武汉长江大桥 · 万里第一桥", caption_en="WUHAN YANGTZE BRIDGE · GRAND SPAN", short_label="武汉长江大桥"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="清凉寨山脊 · 晴空云海", caption_en="QINGLIANGZHAI · SUNLIT CLOUD RIDGE", short_label="清凉寨云海"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="武大老斋舍 · 樱花云冠", caption_en="WUHAN UNIVERSITY · CHERRY BLOSSOMS", short_label="武大樱花云冠"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="锦里沟峡谷 · 翠崖飞瀑", caption_en="JINLIGOU GORGE · JADE WATERFALL", short_label="锦里沟瀑布"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="古琴台水榭 · 月湖晴影", caption_en="GUQINTAI · MOON LAKE PAVILION", short_label="古琴台月湖"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="东湖杉林 · 落羽秋红", caption_en="EAST LAKE CYPRESS · AUTUMN RIDGE", short_label="东湖红杉秋色"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="黄鹤名楼 · 古建营造图", caption_en="YELLOW CRANE · INK ELEVATION", short_label="黄鹤楼营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="楚韵拱桥 · 水墨画意卷", caption_en="EAST LAKE ARCH · INK WATERCOLOR", short_label="东湖水墨拱桥"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="洪山宝通寺 · 千年洪山塔", caption_en="HONGSHAN PAGODA · EMERALD HILL", short_label="洪山古塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="曾侯乙编钟 · 荆楚礼乐架", caption_en="BIANZHONG BELLS · BRONZE HERITAGE", short_label="曾侯乙编钟"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="琴台大剧院 · 银白流云穹", caption_en="QINTAI THEATRE · SILVER SHELL", short_label="琴台大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="江汉关钟楼 · 百年汉口夜", caption_en="JIANGHAN CUSTOMS · NIGHT CLOCK", short_label="江汉关夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="东湖听涛 · 碧水绿洲岛", caption_en="EAST LAKE ISLAND · TURQUOISE BAY", short_label="东湖绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="木兰天池 · 晴岚群山松云", caption_en="MULAN HEAVEN POOL · MORNING MIST", short_label="木兰天池松云"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="归元古院 · 雅韵月亮门", caption_en="GUIYUAN GARDEN · MOON GATE", short_label="归元寺月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="江城武汉 · 青花长卷", caption_en="WUHAN SKYLINE · COBALT SCROLL", short_label="江城青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="东湖春晓 · 青绿山水卷", caption_en="EAST LAKE SPRING · JADE SCROLL", short_label="东湖青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="蛇山晴空 · 黄鹤楼金光", caption_en="YELLOW CRANE · GOLDEN AUTUMN", short_label="黄鹤楼晴光"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="昙华林老街 · 雕檐青砖门", caption_en="TANHUALIN · HISTORIC COURTYARD", short_label="昙华林老建筑"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.04, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面东湖磨山古桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Wuhan landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Wuhan Mulan Mountain lush emerald pine ridge above billowing white sea of morning clouds, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Wuhan Qingchuan Bridge iconic sweeping crimson-and-white rainbow steel arch spanning across sparkling Hanjiang River water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Wuhan East Lake Lingbomen wooden lakeside walkway with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Wuhan East Lake Moshan emerald forest ridge and Chutiantai pavilion silhouette strictly below Y=52%, ENTIRE upper 48% pure pale-gold morning sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Wuhan East Lake Greenway graceful white-stone arched bridge and wooden pleasure boat mirrored in calm jade water, bridge strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Wuhan Hankou Yangtze River illuminated vintage 1920s Zhiyin luxury steamship glowing in warm amber lights mirrored in dark river water, funnel strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a warm celadon ceramic bowl brimming with steaming savory Hubei pork-rib and pink lotus-root soup garnished with green scallions, curved bowl rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Wuhan Qingchuan Pavilion crimson wooden columns and classical sweeping dark-tile eaves atop Turtle Hill strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Wuhan Yellow Crane Tower illuminated five-tier golden-yellow glazed upturned eaves glowing warmly atop Snake Hill, finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Wuhan Moshan Chu City Gate grand crimson-and-ochre ancient Chu-dynasty rampart and gatehouse strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Wuhan Yingwuzhou Yangtze River Bridge iconic glowing international-orange suspension cables and twin towers mirrored across dark Yangtze River, towers strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Wuhan Yellow Crane Tower radiant imperial-gold glazed upturned corner eaves and intricate dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of historic Wuhan Yangtze River Bridge grand double-deck steel truss span and classical bridge towers stretching cleanly across turquoise Yangtze waters, bridge strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Wuhan Qingliangzhai high emerald mountain ridge and radiant white sea of morning clouds billowing in valleys, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye spring morning panorama looking across Wuhan University historic emerald-glazed tiled dormitory roofs where a sweeping rounded pale-pink cherry blossom cloud canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Wuhan Jinligou valley crystal white waterfall cascading over rounded mossy granite cliff into an emerald pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Wuhan Guqintai classical waterside pavilion mirrored cleanly in sparkling turquoise Moon Lake, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Wuhan East Lake vibrant crimson bald cypress trees lining rounded lake shore with light morning mist, canopy cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Wuhan Yellow Crane Tower drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Wuhan East Lake curved white-stone arched bridge painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Wuhan ancient octagonal Hongshan Pagoda rising cleanly at center atop rounded emerald Hongshan hill under pure blue sky, hill dome cresting at Y=52%." + _DAY + _C,
    "s22": "High-key luminous museum fine-art wide photograph of the ancient Marquis Yi of Zeng bronze Bianzhong chime bells arranged symmetrically on a curved lacquer-and-bronze frame strictly in the lower half (Y=52%..100%), ENTIRE upper half (Y=0%..49%) pure smooth warm-ivory skylight backdrop with ZERO ceiling beams." + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Wuhan Qintai Grand Theatre gleaming silver-white flowing curved shell roof cresting symmetrically at X=50%, Y=52% beside Moon Lake." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Wuhan historic Jianghan Customs House illuminated neoclassical facade and warm golden clock tower mirrored on wet plaza, tower strictly below Y=46%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Wuhan East Lake rounded lush emerald peninsula islands surrounded by sparkling turquoise waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Wuhan Mulan Heaven Pool emerald mountain peaks and sunlit white morning mist positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Wuhan Guiyuan Temple classical yellow-and-gray garden wall with circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Wuhan Yellow Crane Tower, Yangtze Bridge and Qingchuan Pavilion painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald East Lake hills and misty Yangtze waters painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Wuhan Yellow Crane Tower rising gracefully at center above a sweeping rounded golden-green autumn tree canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Wuhan Tanhualin historic quarter symmetrical red-and-gray brick heritage gatehouse with carved eaves positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-lake wide photograph of Wuhan East Lake featuring an elegant white-stone single-arch bridge and distant Chu-style lakeside pavilion silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still lake water, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 15001, "晴朗明媚的清晨航拍武汉木兰山苍翠群峰，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 15002, "晴昼航拍武汉晴川彩虹钢拱大桥：优雅拱桥稳稳居中，下方碧蓝汉江波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 15003, "清晨薄雾武汉东湖凌波门实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，湖面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 15004, "开阔远景航拍暖金色日出晨曦下的武汉磨山翠岭与楚天台，金色云雾丝带缓缓绕山流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 15005, "开阔远景清晨武汉东湖绿道白石拱桥，古典游船缓缓划过碧绿湖面推开柔和波纹，古桥稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 15006, "深邃暗夜下的武汉长江知音号复古游轮实景电影镜头：游轮暖金灯光辉煌倒映暗黑江面，江水轻漾，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 15007, "明朗暖白晨光微距特写：精致青瓷钵中热气腾腾的湖北粉藕排骨汤微澜轻荡，翠绿葱花漂浮，缕缕洁白鲜香热雾袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 15008, "明朗暖白晨光下的武汉晴川阁实景：朱红楚风飞檐古阁端庄位于下半屏，江风薄雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 15009, "夜幕武汉黄鹤楼鎏金燃灯实景电影镜头：深黑夜空下五层金瓦飞檐名楼灯火辉煌，四周微光薄雾轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 15014, "晴朗白昼航拍武汉清凉寨高山翠脊：阳光照耀苍翠山峦，洁白云海在山谷缓缓翻涌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 15016, "明媚晴空下的武汉锦里沟飞瀑实景：晶莹洁白瀑布从青苔圆崖倾泻入翡翠碧潭，水花轻溅雾气轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 15018, "晴朗金秋清晨航拍武汉东湖水上落羽杉林：明媚阳光照亮火红杉林与碧绿湖湾，轻柔白雾缓缓流动，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 15032, "破晓粉金晨雾中的武汉东湖单孔白石拱桥与湖畔楚风古阁镜面湖景电影长镜头：宁静粉米白天空下，轻雾在石桥与远阁间极轻柔飘散，镜面湖水漾起如呼吸般细腻微澜，完整对称倒映。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
