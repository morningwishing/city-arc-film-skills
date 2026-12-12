# -*- coding: utf-8 -*-
"""EP14 Spec: 成都 · 锦官（V5 明亮白昼主调 + 44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）."""

META = {
    "ep_id": "EP14",
    "ep_cn_label": "第二季第14集",
    "slug": "chengdu-opus55",
    "file_prefix": "chengdu_opus55",
    "project_dir": "output/chengdu-opus55",
    "city_display": "成都",
    "short_cn": "成都",
    "outro_cn": "成 都",
    "outro_en": "CHENGDU",
    "cover_hook_cn": "一眼·锦官成都",
    "cover_hook_spaced": "一 眼 · 锦 官 成 都",
    "cover_01_sub": "一条圆弧 · 看尽 33 处天府烟火与雪山公园",
    "cover_title": "成 都",
    "cover_seal": "锦官",
    "cover_verse": "窗含西岭千秋雪  ·  锦江春色入蓉城",
    "seed_base": 14000,
    "act2_titles": [
        ("天府烟火", 210, 255),
        ("雪山公园", 255, 292),
        ("皆在蓉城", 292, 383),
    ],
    "copy_scene_noun": "天府烟火与雪山诗意",
    "copy_highlight": "从西岭雪山日照金山云海、五岔子莫比乌斯白弧桥、锦江白鹭、青花盖碗茉莉三花茶，到晴空都江堰与武侯祠红墙翠竹、夜幕安顺廊桥与双子塔交子环、川西古建营造图与青绿《青城春晓山水卷》，最后停在破晓镜面的锦江安顺廊桥对称倒影。",
    "douyin_title": "一眼故乡·第14集｜成都天府烟火，20秒33镜能认出几处？",
    "douyin_tags": "#成都 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="西岭雪山 · 晴岚云海", caption_en="XILING SNOW MOUNTAIN · CLOUD SEA", short_label="西岭雪山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="五岔子大桥 · 莫比乌斯白弧", caption_en="WUCHAZI BRIDGE · MOBIUS WHITE ARCH", short_label="五岔子大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="兴隆湖湾 · 晨雾白鹭", caption_en="XINGLONG LAKE · MISTY EGRETS", short_label="兴隆湖白鹭"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="青城山晨曦 · 幽岭金霞", caption_en="MOUNT QINGCHENG · GOLDEN SUNRISE", short_label="青城山朝霞"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="都江堰南桥 · 岷江碧波", caption_en="DUJIANGYAN · MINJIANG EMERALD BRIDGE", short_label="都江堰南桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="安顺廊桥 · 锦江夜灯", caption_en="ANSHUN BRIDGE · JINJIANG NIGHT", short_label="安顺廊桥夜景"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="蓉城盖碗茶 · 青花三花盏", caption_en="CHENGDU GAIWAN · JASMINE TEA", short_label="成都青花盖碗茶"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="武侯祠 · 红墙青瓦重檐", caption_en="WUHOUR SHRINE · CRIMSON EAVES", short_label="武侯祠"),

    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="望江楼 · 崇丽阁鎏金夜", caption_en="WANGJIANG TOWER · GOLDEN NIGHT", short_label="望江楼夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="青羊宫八卦亭 · 晴空飞檐", caption_en="QINGYANG PALACE · OCTAGONAL PAVILION", short_label="青羊宫八卦亭"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="交子之环 · 天府璀璨夜", caption_en="JIAOZI RING · GOLDEN NIGHT SKYLINE", short_label="交子之环夜景"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="望江古楼 · 川西飞檐翘角", caption_en="SICHUAN EAVES · CARVED DOUGONG", short_label="川西飞檐翘角"),

    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="合江亭 · 府南两江汇流", caption_en="HEJIANG PAVILION · RIVER CONFLUENCE", short_label="合江亭"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="龙泉山丹景台 · 云海日出脊", caption_en="LONGQUAN RIDGE · CLOUD HORIZON", short_label="龙泉山丹景台"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="杜甫草堂 · 古寺银杏金冠", caption_en="DU FU COTTAGE · GOLDEN GINKGO", short_label="杜甫草堂银杏"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="天台山飞瀑 · 碧潭白练", caption_en="TIANTAI MOUNTAIN · JADE CASCADE", short_label="天台山飞瀑"),

    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="浣花溪公园 · 诗意水榭", caption_en="HUANHUA CREEK · LAKESIDE HALL", short_label="浣花溪水榭"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="西岭秋林 · 红叶彩山晴岚", caption_en="XILING AUTUMN · CRIMSON RIDGE", short_label="西岭秋林"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="川西名楼 · 崇丽阁营造图", caption_en="CHONGLI PAVILION · INK ELEVATION", short_label="崇丽阁营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="锦江九眼桥 · 水墨石拱卷", caption_en="JIUYAN BRIDGE · INK WATERCOLOR", short_label="九眼桥水墨拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="彭州龙兴寺 · 晴空舍利塔", caption_en="LONGXING TEMPLE · EMERALD PAGODA", short_label="龙兴寺宝塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="熊猫基地 · 翠竹圆坡萌影", caption_en="PANDA SANCTUARY · BAMBOO HILL", short_label="大熊猫翠竹坡"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="天府艺术馆 · 银白芙蓉穹", caption_en="TIANFU ART MUSEUM · LOTUS SHELL", short_label="天府艺术馆"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="锦江九眼桥 · 璀璨夜澜", caption_en="JIUYAN BRIDGE · GOLDEN NIGHT", short_label="九眼桥夜景"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="白鹭湾湿地 · 翡翠绿洲", caption_en="EGRET WETLAND · TURQUOISE ISLAND", short_label="白鹭湾湿地"),

    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="川西雪峰 · 晴空云海脊", caption_en="SNOWY PEAKS · MORNING CLOUD SEA", short_label="川西雪峰晴空"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="宽窄巷子 · 青砖翠竹月门", caption_en="KUANZHAI ALLEY · BAMBOO MOON GATE", short_label="宽窄巷子月门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="锦官蓉城 · 青花长卷", caption_en="CHENGDU SKYLINE · COBALT SCROLL", short_label="蓉城青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="青城春晓 · 青绿山水卷", caption_en="QINGCHENG SPRING · JADE SCROLL", short_label="青城青绿山水卷"),

    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="望江翠竹 · 崇丽阁晴晖", caption_en="WANGJIANG PAVILION · GOLDEN BAMBOO", short_label="望江楼晴晖"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="文殊坊古院 · 雕花青瓦门", caption_en="WENSHU COURTYARD · CARVED GATE", short_label="文殊坊雕檐"),

    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.02, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面锦江安顺廊桥"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese Chengdu Sichuan landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."

PLATE_PROMPTS = {
    "s01": "Wide aerial clear-morning panorama of Chengdu Xiling Snow Mountain radiant sunlit white alpine ridge above billowing white sea of clouds, ridge cresting cleanly at X=50%, Y=52%." + _DAY + _C,
    "s02": "Wide sunny daytime aerial drone photograph of Chengdu Wuchazi Bridge sleek sculptural white Mobius-loop arch spanning cleanly across sparkling turquoise river water, bridge arch cresting cleanly at Y=52%." + _DAY + _C,
    "s03": "Poetic misty dawn wide landscape across Chengdu Xinglong Lake calm waters with graceful white egrets gliding low in a gentle convex arc near Y=52% over mirror-still water, ZERO birds above Y=46%." + _DAY + _C,
    "s04": "Wide distant golden-sunrise aerial panorama of Chengdu Mount Qingcheng lush emerald bamboo-and-pine ridge with golden mist ribbon strictly below Y=52%, ENTIRE upper 48% pure pale-gold morning sky." + _DAY + _C,
    "s05": "Wide distant morning photograph of Chengdu Dujiangyan South Bridge traditional tiled covered wooden bridge spanning rushing turquoise Minjiang River strictly below Y=51%." + _DAY + _C,
    "s06": "High-contrast night photograph of Chengdu Anshun Covered Bridge glowing crimson-and-gold arched Ming-style bridge pavilion symmetrically mirrored in dark Jinjiang River water, roof strictly below Y=47%." + _DARK + _C,
    "s07": "High-key sunlit morning macro-close photograph of a traditional Chengdu blue-and-white porcelain covered gaiwan teacup brimming with bright golden jasmine tea steaming softly, curved bowl rim cresting at X=50%, Y=52%, upper Y=0%..48% pure warm-cream sunlit studio backdrop." + _C,
    "s08": "Wide distant crisp morning architectural photograph of Chengdu Wuhou Shrine crimson garden wall and sweeping Sichuan dark-tile upturned hall roofs strictly below Y=49%." + _DAY + _C,
    "s09": "Wide symmetrical night architectural photograph of Chengdu Wangjiang Pavilion illuminated four-tier crimson-and-gold Chongli Tower glowing warmly beside dark bamboo riverfront, finial strictly below Y=45%." + _DARK + _C,
    "s10": "Wide distant bright morning architectural photograph of Chengdu Qingyang Palace octagonal double-eave yellow-and-green glazed Taoist pavilion strictly below Y=49%." + _DAY + _C,
    "s11": "Wide symmetrical night photograph of Chengdu Jiaozi Ring glowing crimson-gold circular pedestrian skybridge looping gracefully against dark urban night reflections, top strictly below Y=46%." + _DARK + _C,
    "s12": "Wide sunlit morning symmetrical close-up of traditional Sichuan Wangjiang Pavilion ornate dark-glazed upturned corner eaves and carved red dougong brackets cresting at X=50%, Y=52%, apex strictly below Y=47%." + _DAY + _C,
    "s13": "Wide sunny clear-morning photograph of Chengdu Hejiang Pavilion graceful octagonal riverside pavilion at turquoise river confluence mirrored cleanly in water, roof strictly below Y=49%." + _DAY + _C,
    "s14": "Wide sunny daytime aerial photograph of Chengdu Longquan Mountain emerald ridge and gleaming golden Danjingtai ring overlook cresting smoothly above white morning clouds at Y=52%." + _DAY + _C,
    "s15": "Distant high-angle bird's-eye autumn morning panorama looking across Chengdu Du Fu Thatched Cottage traditional roofs where a rounded golden ginkgo tree canopy nestles strictly in the lower half (Y=52%..92%), ENTIRE upper 50% pure pale warm-ivory sky." + _DAY + _C,
    "s16": "Wide sunlit daytime photograph of Chengdu Tiantai Mountain crystal white waterfall cascading over rounded mossy emerald cliff into a turquoise pool, crest strictly below Y=51%." + _DAY + _C,
    "s17": "Wide sunny clear-morning photograph of Chengdu Huanhua Creek Park classical lakeside wooden pavilion mirrored cleanly in calm turquoise lotus pond, roofline strictly below Y=49%." + _DAY + _C,
    "s18": "Wide sunny golden-autumn aerial photograph of Chengdu Xiling autumn foothills glowing with crimson maple and golden pine ridges above soft valley mist, ridge cresting cleanly at Y=52%." + _DAY + _C,
    "s19": "Minimalist fine-art traditional Chinese ink-and-celadon architectural elevation drawing on bright warm ivory Xuan paper, entire Chengdu Wangjiang Chongli Pavilion drawn delicately in the lower half (Y=51%..92%) strictly below Y=50%." + _BRIGHT_PAPER,
    "s20": "Fine-art Chinese ink-and-light-watercolor illustration on warm cream Xuan paper depicting Chengdu Jiuyan nine-arch ancient stone bridge over calm Jinjiang River painted strictly below Y=51%." + _BRIGHT_PAPER,
    "s21": "Wide sunny clear-morning landscape photograph of Chengdu Pengzhou Longxing Temple soaring classical spire pagoda rising cleanly at center above a sweeping rounded emerald hill canopy under pure blue sky, dome cresting at Y=52%." + _DAY + _C,
    "s22": "Wide sunny clear-morning landscape photograph of Chengdu Giant Panda sanctuary featuring two adorable giant pandas resting peacefully on a sweeping rounded emerald bamboo-and-grass hill cresting cleanly at X=50%, Y=53% strictly in the lower half." + _DAY + _C,
    "s23": "Wide sunny blue-sky morning architectural photograph of Chengdu Tianfu Art Museum gleaming white curved hibiscus-petal roof sweeping symmetrically over shimmering lake at X=50%, Y=52%." + _DAY + _C,
    "s24": "Wide symmetrical night photograph of Chengdu Jiuyan Bridge illuminated warm golden stone arches reflected across dark shimmering Jinjiang River water, bridge strictly below Y=47%." + _DARK + _C,
    "s25": "Wide sunny clear-morning aerial photograph of Chengdu Egret Bay Wetland rounded lush emerald island surrounded by sparkling turquoise waters, island cresting cleanly at Y=52%." + _DAY + _C,
    "s26": "Wide distant high-key morning panorama of western Sichuan sunlit snow-dusted mountain ridges above white morning cloud sea positioned compactly strictly below Y=50%." + _DAY + _C,
    "s27": "Wide distant sunlit morning architectural photograph of Chengdu Kuanzhai Alley classical gray-brick courtyard wall with circular bamboo moon-gate strictly below Y=50%, ZERO overhanging branches." + _DAY + _C,
    "s28": "Minimalist fine-art cobalt blue-and-white architectural elevation scroll on warm pale-cream Xuan paper, entire Chengdu Anshun Covered Bridge, Wangjiang Pavilion and Dujiangyan arches painted compactly strictly below Y=50%." + _BRIGHT_PAPER,
    "s29": "Minimalist Song-dynasty Chinese blue-green mineral pigment landscape scroll on warm pale-cream Xuan paper, sweeping emerald Qingcheng mountains and misty Minjiang waters painted strictly below Y=50%." + _BRIGHT_PAPER,
    "s30": "Wide sunny golden-morning photograph of Chengdu Wangjiang Pavilion rising gracefully at center above a sweeping rounded golden-green bamboo and ginkgo canopy under pure blue sky, canopy cresting at Y=53%." + _DAY + _C,
    "s31": "Wide distant sunlit morning architectural photograph of Chengdu Wenshu Monastery Quarter symmetrical gray-brick Sichuan courtyard gatehouse with carved upturned eaves positioned compactly strictly below Y=50%." + _DAY + _C,
    "s32": "Serene pastel-dawn mirror-river wide photograph of Chengdu Jinjiang River featuring the graceful multi-arch Anshun Covered Bridge silhouetted softly in pale rose-gold morning mist, symmetrically reflected in glass-still water, highest roofline strictly below Y=48%." + _BRIGHT_PAPER + _C,
}

VIDEO_SPECS = {
    "s01": (33, 14001, "晴朗明媚的清晨航拍成都西岭雪山洁白雪脊，蓬松洁白云海在群山间缓缓漫涌流淌，上方浅蓝暖白晴空通透明亮。极稳重缓慢无人机前推，无文字。"),
    "s02": (41, 14002, "晴昼航拍成都五岔子莫比乌斯白色弧形大桥：优雅白弧稳稳居中，下方碧蓝河面波光粼粼流动，上方纯净晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s03": (33, 14003, "清晨薄雾成都兴隆湖湾实景：成群洁白白鹭展翅沿低空柔和弧线优雅滑翔掠水，湖面漾起细腻涟漪，上方淡白晴空纯净留白无飞鸟。平稳缓慢推镜，无文字。"),
    "s04": (33, 14004, "开阔远景航拍暖金色日出晨曦下的成都青城山苍翠竹岭，金色云雾丝带缓缓绕山流淌，山脊稳居下半屏，上半屏暖金晴空绝对纯净留白。平稳缓慢前推，无文字。"),
    "s05": (33, 14005, "开阔远景清晨成都都江堰南桥与奔流碧绿岷江，清澈翡翠江水在古廊桥下奔涌泛起细腻波纹，廊桥稳居下半屏，上半屏晴空绝对开阔纯净。平稳缓慢前推，无文字。"),
    "s06": (33, 14006, "深邃暗夜下的成都锦江安顺廊桥实景电影镜头：朱红鎏金多拱廊桥灯火通明对称倒映暗黑江面，江波轻漾，上方夜空绝对纯黑洁净。极稳重缓慢正推，无文字。"),
    "s07": (33, 14007, "明朗暖白晨光微距特写：精致成都青花盖碗中清澈金黄的三花茉莉茶汤微澜轻荡，缕缕洁白茶香轻烟袅袅升腾，上方暖米白背景纯净无杂物。极平稳微距推进，无文字。"),
    "s08": (33, 14008, "明朗暖白晨光下的成都武侯祠红墙重檐实景：川西古建飞檐端庄位于下半屏，晨风微雾轻拂，上方浅蓝晴空绝对洁净。平稳缓慢推镜，无文字。"),
    "s09": (33, 14009, "夜幕成都望江楼崇丽阁鎏金燃灯实景电影镜头：深黑夜空下四重飞檐名楼灯火辉煌，四周微光薄雾轻流，上方纯黑夜空绝对洁净。极稳重缓慢正推，无文字。"),
    "s14": (33, 14014, "晴朗白昼航拍成都龙泉山丹景台：苍翠山脊与金色圆环观景台沐浴晨阳，洁白云海缓缓翻涌，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s16": (33, 14016, "明媚晴空下的成都天台山飞瀑实景：晶莹洁白瀑布从圆润青苔崖壁奔涌倾泻入翡翠碧潭，水雾轻扬，上方明亮天光纯净。平稳缓慢推进，无文字。"),
    "s18": (33, 14018, "晴朗金秋清晨航拍成都西岭漫山彩林红叶山脊：阳光照亮绚丽红枫与翠松，轻柔白雾在山谷缓流，上方晴空通透明亮。平稳缓慢无人机前推，无文字。"),
    "s32": (65, 14032, "破晓粉金晨雾中的成都锦江安顺廊桥镜面江景电影长镜头：宁静粉米白天空下，轻雾在多拱古廊桥间极轻柔飘散，镜面江水漾起如呼吸般细腻微澜，完整对称倒映廊桥。极慢克制平稳推镜，上方粉米白天空绝对洁净无杂物，无文字。"),
}
