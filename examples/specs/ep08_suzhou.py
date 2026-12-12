# -*- coding: utf-8 -*-
"""EP08 Spec: 苏州 · 姑苏（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP08",
    "ep_cn_label": "第二季第8集",
    "slug": "suzhou-opus55",
    "file_prefix": "suzhou_opus55",
    "project_dir": "output/suzhou-opus55",
    "city_display": "苏州",
    "short_cn": "苏州",
    "outro_cn": "苏 州",
    "outro_en": "SUZHOU · GUSU",
    "cover_hook_cn": "一眼·姑苏苏州",
    "cover_hook_spaced": "一 眼 · 姑 苏 苏 州",
    "cover_01_sub": "一条圆弧 · 看尽 33 处江南烟雨与粉墙黛瓦",
    "cover_title": "苏 州",
    "cover_seal": "姑苏",
    "cover_verse": "江南烟雨姑苏月  ·  粉墙黛瓦小桥流",
    "seed_base": 8000,
    "act2_titles": [
        ("江南烟雨", 210, 255),
        ("粉墙黛瓦", 255, 292),
        ("皆入姑苏", 292, 383),
    ],
    "copy_scene_noun": "江南园林与水乡风华",
    "copy_highlight": "从太湖穹窿山晴岚云海、金鸡湖白弧大桥、阳澄湖白鹭、明前青瓷碧螺春，到晴空虎丘塔、拙政园粉墙黛瓦、七里山塘夜灯与东方之门华光、苏式园林营造图与青绿《太湖春晓山水卷》，最后停在破晓镜面的平江路双石拱桥。",
    "douyin_title": "一眼故乡·第8集｜姑苏江南烟雨，20秒33镜你能认出几处？",
    "douyin_tags": "#苏州 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="太湖穹窿山 · 晴岚云海", caption_en="QIONGLONG MOUNTAIN · SUNLIT CLOUDS", short_label="穹窿山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="金鸡湖 · 现代白弧大桥", caption_en="JINJI LAKE · WHITE ARCH BRIDGE", short_label="金鸡湖白弧桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="太湖湿湾 · 晨雾白鹭", caption_en="TAIHU WETLAND · MISTY EGRETS", short_label="太湖晨雾白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="天平山晨曦 · 翠岭金霞", caption_en="TIANPING HILL · GOLDEN SUNRISE", short_label="天平山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="枫桥古运河 · 石拱乌篷", caption_en="FENGQIAO CANAL · STONE ARCH BOAT", short_label="枫桥运河乌篷"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="七里山塘 · 运河夜灯", caption_en="SHANTANG STREET · NIGHT LANTERNS", short_label="七里山塘夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="洞庭碧螺春 · 青瓷茶盏", caption_en="BILUOCHUN TEA · CELADON CUP", short_label="洞庭碧螺春茶"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="拙政园 · 荷风四面亭", caption_en="HUMBLE ADMINISTRATOR · LOTUS PAVILION", short_label="拙政园荷风亭"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="寒山寺 · 普明宝塔夜色", caption_en="HANSHAN TEMPLE · GOLDEN NIGHT", short_label="寒山寺夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="盘门水陆城门 · 瑞光古垣", caption_en="PANMEN WATER GATE · ANCIENT WALL", short_label="盘门水城门"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="金鸡湖 · 东方之门夜明", caption_en="GATE OF THE ORIENT · NIGHT SKYLINE", short_label="东方之门夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="虎丘云岩寺塔 · 千年斜塔", caption_en="TIGER HILL · LEANING PAGODA", short_label="虎丘云岩寺塔"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="宝带桥 · 五十三孔长虹", caption_en="BAODAI BRIDGE · FIFTY-THREE ARCHES", short_label="宝带古桥"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="西山缥缈峰 · 太湖云波", caption_en="XISHAN PEAK · TAIHU CLOUDS", short_label="西山缥缈峰"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="天平古寺 · 丹枫银杏冠", caption_en="TIANPING TEMPLE · AUTUMN MAPLES", short_label="天平山红枫"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="狮子林假山 · 叠石清瀑", caption_en="LION GROVE · WATERFALL GROTTO", short_label="狮子林叠石飞瀑"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="留园涵碧山房 · 碧水池阁", caption_en="LINGERING GARDEN · JADE POND", short_label="留园涵碧山房"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="东山雕花岭 · 橘林秋岚", caption_en="DONGSHAN RIDGE · AUTUMN MIST", short_label="太湖东山秋岚"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="苏式园林 · 沧浪亭营造图", caption_en="SUZHOU PAVILION · INK ELEVATION", short_label="沧浪亭营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="周庄双桥 · 水墨单拱卷", caption_en="ZHOUZHUANG · INK TWIN BRIDGES", short_label="周庄水墨双桥"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="报恩寺 · 北寺塔翠林", caption_en="NORTH TEMPLE · ANCIENT PAGODA", short_label="北寺塔翠林"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="苏州博物馆 · 粉墙几何山", caption_en="SUZHOU MUSEUM · GEOMETRIC ROOFS", short_label="苏州博物馆"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="苏州湾大剧院 · 丝绸银飘带", caption_en="SUZHOU BAY · SILK RIBBON THEATRE", short_label="苏州湾大剧院"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="网师园 · 夜花园亭台灯影", caption_en="MASTER OF NETS · NIGHT REFLECTION", short_label="网师园夜花园"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="阳澄湖 · 莲花岛绿洲", caption_en="YANGCHENG LAKE · LOTUS ISLAND", short_label="阳澄湖莲花岛"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="灵岩山 · 晴岚塔影松坡", caption_en="LINGYAN HILL · MORNING PINE MIST", short_label="灵岩山松坡"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="耦园幽径 · 粉墙月亮门", caption_en="COUPLE GARDEN · WHITE MOON GATE", short_label="耦园月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="姑苏古城 · 青花长卷", caption_en="GUSU SKYLINE · COBALT SCROLL", short_label="姑苏青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="太湖春晓 · 青绿山水卷", caption_en="TAIHU SPRING · JADE SCROLL", short_label="太湖青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="瑞光古塔 · 银杏晴光", caption_en="RUIGUANG PAGODA · GOLDEN AUTUMN", short_label="瑞光古塔晴光"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="同里古镇 · 黛瓦马头墙", caption_en="TONGLI WATER TOWN · GABLE ROOFS", short_label="同里粉墙黛瓦"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面平江路古拱桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Suzhou Jiangnan landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial morning panorama of Suzhou Qionglong Mountain lush emerald bamboo and pine ridge with soft white morning clouds billowing in lower valleys, mountain ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Suzhou Jinji Lake sleek white steel arch bridge sweeping cleanly across shimmering turquoise lake water in a gentle convex arc at X=50%, Y=52%, distant skyline low on horizon." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Taihu Lake lotus bay with low Suzhou waterside pavilion and graceful flock of white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Suzhou Tianping Mountain emerald pine ridge and delicate golden mist ribbon curving strictly below Y=52%, ENTIRE upper 48% pure pale-gold morning sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Suzhou Fengqiao Ancient Canal single-arch gray-stone bridge, whitewashed canal houses and wooden black-awning boat positioned compactly strictly below Y=52%, ZERO tall willow branches in upper half." + _DAY + _C,
    "s06": "High-contrast night photograph of Suzhou Qili Shantang Canal illuminated single-arch stone bridge and warm red silk lanterns reflected in dark canal water, bridge arch and low eaves strictly below Y=48%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a handcrafted celadon porcelain teacup brimming with bright jade-green Dongting Biluochun tea and tender swirling tea buds steaming gently, curved celadon rim cresting cleanly at X=50%, Y=52%, upper Y=0%..48% pure luminous warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant bright morning architectural photograph of Suzhou Humble Administrator's Garden graceful upturned dark-tile lotus pavilion surrounded by jade water lilies, entire pavilion strictly below Y=49% under pure pale-azure sky." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Suzhou Hanshan Temple illuminated golden multi-tier Puming Pagoda glowing warmly above dark garden walls, centered spire strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant morning panoramic photograph of Suzhou Panmen ancient gray-brick water-and-land city gate archway mirrored cleanly in turquoise moat water, entire gatehouse strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night waterfront photograph of Suzhou Jinji Lake Gate of the Orient illuminated twin-arch skyscraper and sparkling lakeside plaza mirrored in dark water, top arch strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning photograph of Suzhou Tiger Hill iconic octagonal brick Yunyan Leaning Pagoda rising cleanly at center above a sweeping rounded emerald hill canopy, hillside cresting at Y=52% under pure clear blue sky." + _DAY + _C,
    "s13": "Wide sunny daytime aerial photograph of Suzhou Baodai Ancient Stone Bridge fifty-three pale granite arches curving gracefully across calm turquoise Grand Canal waters, bridge arc cresting cleanly at Y=52%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Taihu Xishan Piaomiao Peak emerald island ridge and sweeping silver morning clouds over turquoise lake, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Suzhou Tianping Temple ancient gray-tiled roofs where a rounded crimson maple and golden ginkgo canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Suzhou Lion Grove classical limestone rockery arch with crystal white spring water cascading down rounded mossy Taihu rocks into an emerald pond, rockery crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Suzhou Lingering Garden classical white-wall dark-tile lakeside hall mirrored cleanly in turquoise lotus pond, entire hall roof strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Suzhou Dongshan Peninsula orchard hills glowing in warm amber and emerald beside misty Taihu Lake, hill ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Suzhou Canglang Pavilion drawn delicately in the lower half (Y=51%..92%) with roof finial strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Zhouzhuang ancient twin stone arch bridges over calm canal water painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Suzhou North Temple Pagoda rising cleanly at center above a sweeping rounded emerald wooded garden dome beside calm pond water, dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide high-key sunlit architectural photograph of I.M. Pei's Suzhou Museum crisp whitewashed geometric pitched dark-slate roofs and central reflective courtyard pond positioned strictly in the lower half below Y=50%." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Suzhou Bay Cultural Centre gleaming silver-white silk-ribbon curved roof shell cresting symmetrically at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Suzhou Master of the Nets Garden illuminated lakeside pavilions and warm golden arched bridge reflections glowing over dark mirror pond, roofs strictly below Y=46%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Suzhou Yangcheng Lake rounded lush emerald Lotus Island surrounded by sparkling turquoise water and low gliding egrets, island shoreline cresting at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of Suzhou Lingyan Hill gentle pine ridge and sunlit white morning mist positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Suzhou Couple's Retreat Garden whitewashed walls with circular moon-gate and low bamboo strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Suzhou Tiger Hill Pagoda, arched stone bridge and whitewashed gables painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Taihu islands and misty distant sails painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Suzhou Ruiguang Ancient Pagoda rising gracefully at center above a sweeping rounded golden ginkgo tree canopy and classical gray-tile temple eaves under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Tongli Water Town symmetrical whitewashed horse-head gable walls and curved gray-tile canal gatehouse positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-water wide photograph of Suzhou Pingjiang Road ancient single-arch stone bridge and delicate whitewashed dark-tile waterside cottages silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still canal water, highest roofline strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 8001, "晴朗明媚的清晨航拍苏州穹窿山翠竹青松群峰，洁白蓬松云海在山谷间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮无杂物。极稳重缓慢前推镜头，无文字。"),
    "s02": (41, 8002, "晴昼航拍苏州金鸡湖洁白钢拱大桥：大桥弧线稳稳居中，下方碧蓝湖面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 8003, "清晨薄雾太湖湿湾实景：成群洁白白鹭展翅沿低空柔和弧线优雅掠水滑翔，湖面漾起细腻涟漪，上方淡白晴空保持纯净留白无飞鸟遮挡。平稳缓慢推镜，无文字。"),
    "s04": (33, 8004, "开阔远景航拍暖金色晨曦下的苏州天平山翠岭，金色薄雾丝带缓缓绕山流淌，山脊稳居画面下半部，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 8005, "开阔远景清晨苏州枫桥古运河单孔青石拱桥，一叶乌篷摇橹船缓缓穿桥而过推开柔和碧波，建筑与桥位于下半屏，上半屏晴空绝对开阔无树枝。平稳缓慢前推，无文字。"),
    "s06": (33, 8006, "深邃暗夜下的苏州七里山塘运河实景电影镜头：青石古拱桥与两岸红灯笼倒映漆黑河面，水波微漾灯笼轻摇，上方夜空保持绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 8007, "明朗暖白晨光微距特写：青瓷茶盏中碧绿清透的洞庭碧螺春茶汤微澜荡漾，嫩绿茶芽舒展，缕缕洁白细腻茶烟袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 8008, "明媚清晨苏州拙政园荷风四面亭实景：青瓦飞檐古亭稳居画面下半部，碧绿荷叶与清澈池水随微风轻漾，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 8009, "夜幕苏州寒山寺普明宝塔鎏金燃灯实景电影镜头：深黑夜空下金色重檐宝塔灯火温润，四周薄雾微光轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 8014, "晴朗白昼航拍太湖西山缥缈峰苍翠岛岭，洁白轻柔云雾在湖光山色间缓缓流淌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 8016, "明媚晴空下的苏州狮子林太湖石假山实景：晶莹洁白泉瀑顺着青苔圆石倾泻入碧潭，水花轻溅雾气氤氲，上方明亮晴空纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 8018, "晴朗金秋清晨航拍太湖东山红枫橘林山脊：明媚阳光照亮绚丽秋色，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 8032, "破晓粉金晨雾中的苏州平江路单孔青石拱桥与粉墙黛瓦水巷镜面长镜头：宁静粉米白天空下，薄雾轻柔飘散，镜面河水漾起如呼吸般细腻微澜，完整对称倒映石桥水阁。极慢克制平稳推镜，上方粉米白天空保持绝对洁净无杂物，无文字。"),
}
