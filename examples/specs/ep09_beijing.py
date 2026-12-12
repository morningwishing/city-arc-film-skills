# -*- coding: utf-8 -*-
"""EP09 Spec: 北京 · 京华（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP09",
    "ep_cn_label": "第二季第9集",
    "slug": "beijing-opus55",
    "file_prefix": "beijing_opus55",
    "project_dir": "output/beijing-opus55",
    "city_display": "北京",
    "short_cn": "北京",
    "outro_cn": "北 京",
    "outro_en": "BEIJING · PEKING",
    "cover_hook_cn": "一眼·京华北京",
    "cover_hook_spaced": "一 眼 · 京 华 北 京",
    "cover_01_sub": "一条圆弧 · 看尽 33 处紫禁风云与中轴万象",
    "cover_title": "北 京",
    "cover_seal": "京华",
    "cover_verse": "紫禁风云中轴阔  ·  天坛祈年映京华",
    "seed_base": 9000,
    "act2_titles": [
        ("紫禁风云", 210, 255),
        ("中轴万象", 255, 292),
        ("皆聚京华", 292, 383),
    ],
    "copy_scene_noun": "皇家气象与中轴万象",
    "copy_highlight": "从八达岭长城晴岚云海、新首钢白弧大桥、什刹海晨鸽、景泰蓝盖碗茉莉香片，到晴空故宫太和殿与角楼、夜幕天坛祈年殿与国家大剧院、紫禁古建营造图与青绿《燕山春晓山水卷》，最后停在破晓镜面的颐和园昆明湖十七孔桥。",
    "douyin_title": "一眼故乡·第9集｜北京中轴万象，20秒33镜你能认出几处？",
    "douyin_tags": "#北京 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="八达岭长城 · 晴岚云海", caption_en="BADALING GREAT WALL · CLOUD SEA", short_label="八达岭长城云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="永定河 · 新首钢钢弧大桥", caption_en="YONGDING RIVER · SHOUGANG ARCH BRIDGE", short_label="新首钢大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="什刹海银锭桥 · 晨雾白鸽", caption_en="SHICHAHAI LAKE · MORNING DOVES", short_label="什刹海白鸽"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="香山晨曦 · 西山金霞", caption_en="FRAGRANCE HILLS · GOLDEN SUNRISE", short_label="香山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="颐和园玉带桥 · 昆明碧波", caption_en="SUMMER PALACE · JADE BELT BRIDGE", short_label="颐和园玉带桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="正阳门箭楼 · 前门夜灯", caption_en="ZHENGYANG GATE · NIGHT LANTERNS", short_label="正阳门夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="景泰蓝盖碗 · 京韵茉莉茶", caption_en="CLOISONNE BOWL · JASMINE TEA", short_label="京韵茉莉香片"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="故宫太和殿 · 鎏金重檐", caption_en="FORBIDDEN CITY · SUPREME HARMONY", short_label="故宫太和殿"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="天坛祈年殿 · 宝蓝夜辉", caption_en="TEMPLE OF HEAVEN · GOLDEN NIGHT", short_label="天坛祈年殿夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="北京鼓楼 · 中轴红墙", caption_en="BEIJING DRUM TOWER · CENTRAL AXIS", short_label="北京鼓楼"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="国家大剧院 · 璀璨水镜夜", caption_en="NATIONAL CENTRE · NIGHT REFLECTION", short_label="国家大剧院夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="紫禁城飞檐 · 琉璃脊兽", caption_en="IMPERIAL EAVES · GLAZED ROOF", short_label="故宫琉璃飞檐"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="故宫角楼 · 护城河晴影", caption_en="CORNER WATCHTOWER · IMPERIAL MOAT", short_label="故宫角楼"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="慕田峪长城 · 燕山秋脊", caption_en="MUTIANYU GREAT WALL · AUTUMN RIDGE", short_label="慕田峪长城"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="红墙金秋 · 千年银杏冠", caption_en="CRIMSON WALLS · GOLDEN GINKGO", short_label="红墙银杏"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="黑龙潭峡谷 · 飞瀑青崖", caption_en="HEILONGTAN GORGE · CASCADE CLIFF", short_label="密云黑龙潭飞瀑"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="景山万春亭 · 俯瞰紫禁金顶", caption_en="JINGSHAN PAVILION · IMPERIAL VIEW", short_label="景山万春亭"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="坡峰岭 · 红叶漫山晴岚", caption_en="POFENGLING · CRIMSON AUTUMN PEAKS", short_label="坡峰岭红叶"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="天坛祈年殿 · 古建营造图", caption_en="HALL OF PRAYER · TIMBER ELEVATION", short_label="祈年殿营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="卢沟古桥 · 水墨石拱卷", caption_en="MARCO POLO BRIDGE · INK SCROLL", short_label="卢沟桥水墨"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="北海公园 · 琼华岛白塔", caption_en="BEIHAI PARK · WHITE DAGOBAS", short_label="北海白塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="颐和园 · 万寿山佛香阁", caption_en="SUMMER PALACE · FOXING PAVILION", short_label="颐和园佛香阁"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="国家大剧院 · 钛金银白穹", caption_en="NATIONAL THEATRE · TITANIUM DOME", short_label="国家大剧院晴空"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="奥林匹克公园 · 鸟巢夜辉", caption_en="BIRD'S NEST · GOLDEN NIGHT", short_label="鸟巢夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="雁栖湖 · 碧水绿洲岛影", caption_en="YANQI LAKE · EMERALD PENINSULA", short_label="雁栖湖绿洲"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="司马台长城 · 晨雾雄关", caption_en="SIMATAI WALL · MORNING PEAKS", short_label="司马台长城"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="恭王府 · 蝠池月门雅苑", caption_en="PRINCE GONG MANSION · MOON GATE", short_label="恭王府月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="北京中轴 · 青花长卷", caption_en="BEIJING AXIS · COBALT SCROLL", short_label="京华青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="燕山春晓 · 青绿山水卷", caption_en="YANSHAN SPRING · JADE SCROLL", short_label="燕山青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="天宁寺古塔 · 金秋晴晖", caption_en="TIANNING PAGODA · AUTUMN SUN", short_label="天宁寺古塔"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="京城四合院 · 垂花门檐", caption_en="BEIJING SIHEYUAN · CARVED GATE", short_label="北京四合院门楼"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面颐和园十七孔桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Beijing landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Badaling Great Wall ancient gray-stone battlements winding across lush emerald Yanshan mountain ridge above billowing white clouds, ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Beijing New Shougang Bridge sleek white sculptural curved steel arch spanning across sparkling Yongding River water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Beijing Shichahai lake and Yinding white stone bridge with a graceful flock of white Beijing pigeons gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Beijing Fragrance Hills emerald pine ridge and delicate golden mist ribbon curving strictly below Y=52%, ENTIRE upper 48% pure pale-gold morning sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Beijing Summer Palace elegant white-marble single-arch Jade Belt Bridge mirrored cleanly in calm Kunming Lake water with wooden boat, bridge arch strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Beijing Zhengyangmen Arrow Tower illuminated imperial crimson walls, arched stone gateway and warm red lanterns reflected on wet plaza stone, roofline strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of an exquisite Beijing cloisonne enamel covered porcelain gaiwan bowl brimming with clear golden jasmine tea and floating white jasmine blossoms steaming gently, curved bowl rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning symmetrical architectural photograph of Beijing Forbidden City Hall of Supreme Harmony golden glazed double-eave roof atop three white marble balustrades, highest roof strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Beijing Temple of Heaven Hall of Prayer for Good Harvests illuminated sapphire-blue triple conical roof glowing in warm imperial gold atop white marble circular terrace, centered golden finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Beijing ancient crimson Drum Tower double-eave gray-tile roof and wide square pedestal, entire tower strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Beijing National Centre for the Performing Arts glowing titanium-and-glass ellipsoidal dome perfectly mirrored in dark reflective water pool, dome crest strictly below Y=47%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of Beijing Forbidden City imperial golden-yellow glazed upturned eaves and intricate blue-green dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Beijing Forbidden City Northwest Corner Watchtower intricate multi-gable golden roof mirrored cleanly in turquoise imperial moat water, roof strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Mutianyu Great Wall stone ramparts winding over sunlit autumn granite mountain ridge above radiant white cloud sea, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Beijing imperial crimson palace walls and gray-tiled courtyard roofs where a rounded golden ginkgo tree canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Beijing Miyun Heilongtan mountain canyon crystal white waterfall cascading over a wide rounded granite cliff into an emerald pool, waterfall crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning panoramic photograph of Beijing Jingshan Park Wanchun Pavilion golden glazed roof perched atop rounded emerald pine hill, pavilion strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Beijing Pofengling vibrant crimson cotinus maple mountain ridge with gentle morning mist in valleys, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Temple of Heaven Hall of Prayer drawn delicately in the lower half (Y=51%..92%) with finial strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Beijing Marco Polo Bridge (Lugou Bridge) multi-arch stone bridge over calm Yongding River strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Beijing Beihai Park White Dagoba rising cleanly at center atop rounded emerald Qionghua Island beside shimmering lake water, island hill dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny morning panoramic photograph of Beijing Summer Palace Longevity Hill and Tower of Buddhist Incense framed symmetrically across sparkling Kunming Lake, entire hillside pavilion strictly below Y=50%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Beijing National Centre for the Performing Arts gleaming silver titanium curved ellipsoid dome reflected in bright water, dome cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Beijing National Stadium (Bird's Nest) glowing crimson-and-gold interwoven curved steel lattice dome reflected in wet plaza, dome strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Beijing Yanqi Lake rounded lush green peninsula island surrounded by sparkling turquoise water and sunlit distant hills, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Simatai Great Wall mountain peaks and sunlit sea of white clouds positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Beijing Prince Gong's Mansion classical crimson-and-gray garden wall with central circular moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Temple of Heaven, Forbidden City gate and seventeen-arch bridge painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Yanshan peaks and Great Wall silhouette painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Beijing ancient octagonal Tianning Temple Pagoda rising gracefully at center above a sweeping rounded golden ginkgo canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of classic Beijing Siheyuan courtyard symmetrical gray-brick tiled gatehouse with vermilion doors and carved upturned eaves positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-lake wide photograph of Beijing Summer Palace Kunming Lake Seventeen-Arch White Marble Bridge sweeping gracefully across glass-still water with distant Longevity Hill silhouette in pale rose-gold morning mist, symmetrically reflected, highest silhouette strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 9001, "晴朗明媚的清晨航拍北京八达岭长城雄关蜿蜒翠岭，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 9002, "晴昼航拍北京永定河新首钢白色钢拱大桥：优雅弧形桥拱稳稳居中，下方碧波粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 9003, "清晨薄雾北京什刹海银锭桥实景：成群洁白京城白鸽沿低空柔和弧线优雅滑翔掠水，湖面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 9004, "开阔远景航拍暖金色日出晨曦下的北京香山翠岭，金色云雾丝带缓缓绕山流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 9005, "开阔远景清晨北京颐和园昆明湖汉白玉单孔玉带桥，游船轻划碧水推开柔和涟漪，古桥稳居下半屏，上半屏晴空绝对开阔纯净无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 9006, "深邃暗夜下的北京正阳门箭楼实景电影镜头：朱红城楼暖金灯火通明，红灯笼随微风轻摇，上方夜空保持绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 9007, "明朗暖白晨光微距特写：精致景泰蓝盖碗中清澈金黄的老北京茉莉香片茶汤微澜轻荡，洁白茉莉花瓣舒展，缕缕细腻热气袅袅升腾，上方暖米白背景纯净。极平稳微距推进，无文字。"),
    "s08": (33, 9008, "明朗暖白晨光下的北京故宫太和殿实景镜头：金瓦重檐与汉白玉须弥座巍然居中位于下半屏，晨风微雾轻拂，上方浅蓝暖白晴空纯净。平稳缓慢推镜，无文字。"),
    "s09": (33, 9009, "夜幕北京天坛祈年殿燃灯实景电影镜头：深黑夜空下宝蓝鎏金三重圆顶与汉白玉圆台璀璨辉映，微光薄雾轻柔流动，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 9014, "晴朗白昼航拍北京慕田峪长城秋色山脊，阳光照耀蜿蜒敌楼与漫山彩林，洁白云海在山谷间缓缓翻涌，上方晴空通透明亮。平稳缓慢前推，无文字。"),
    "s16": (33, 9016, "明媚晴空下的北京密云黑龙潭飞瀑实景：晶莹洁白瀑布从圆润花岗岩崖壁奔涌倾泻入翡翠碧潭，水雾轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 9018, "晴朗金秋清晨航拍北京坡峰岭漫山红叶山脊：明媚阳光照亮火红黄栌与苍翠松林，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 9032, "破晓粉金晨雾中的北京颐和园昆明湖十七孔桥镜面水景电影长镜头：宁静粉米白天空下，薄雾在汉白玉连拱古桥间轻柔飘散，镜面湖水漾起如呼吸般细腻微澜，完整对称倒映长桥。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
