<div align="center">

<img src="../../assets/logo.svg" alt="City Arc Film Logo" width="84" height="84" /> &nbsp;&nbsp; <img src="../../assets/ruomushuzhou-logo.png" alt="若木書舟 ruomushuzhou Logo" width="84" height="84" />

# City Arc Film Skills · 20秒33カット 放物線アーク固定 都市映像ワークフロー＆スキルライブラリ

**ゼロコスト AI 映像制作ワークフロー ＆ マルチエージェント標準スキルライブラリ（V5）**

<sub>制作・オープンソース提供：**若木书舟（Ruomu Shuzhou / `ruomushuzhou`）**</sub>

[简体中文](../../README.md) · [English](README.en.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md)

[![Online 1080p Cinema](https://img.shields.io/badge/🎬_1080p_オンラインシアター-24fps_ステレオ-e6b450?style=for-the-badge)](https://morningwishing.github.io/city-arc-film-skills/?lang=ja)
[![GitHub Release](https://img.shields.io/badge/📦_無劣化マスターDL-v1.0.0_(EP01--EP04)-256d68?style=for-the-badge)](https://github.com/morningwishing/city-arc-film-skills/releases/tag/v1.0.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](../../LICENSE)

</div>

> **Antigravity / Claude Code / Codex / Cursor / ComfyUI** 対応のオープンソース都市映像制作ワークフロー＆スキルライブラリです。
> 都市名を入力するだけで、AI エージェントが **追加 API コスト ¥0** で **20.000秒 / 24fps / 480フレーム / 33カット** のシネマティック短編を一気通貫で自動制作します：**32 箇所の凸アーク名所企画 → 余白重視ベース画像生成 → 13 本の I2V 動画生成 → 97列 CIE-Lab 放物線自動ロック（`Y = 50.50%`）→ `44pt/17.5pt` 非干渉バイリンガル曲線字幕 → 和音同期 2 段階エンディング → 6 項目の自動品質ゲート → 16:9 / 9:16 書き出し＆東洋書道カバー 4 比率**。

---

## 🎬 公開済み映像ショーケース（第1弾：EP01 青島 〜 EP04 煙台・威海）

<div align="center">

<a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep01" title="1080p 音声付きオンラインシアターで再生">
  <img src="../assets/hero_arc_montage_ep01_ep04.gif" alt="EP01-EP04 放物線アーク固定プレビュー" width="760" />
</a>

*▲ 自動再生モンタージュ（青島 → 済南 → 泰安・曲阜 → 煙台・威海）：すべての異なる風景シルエットが `Y = 50.50%` の放物線上に精密ロックされます。下のカードをクリックすると **[1080p ステレオ音声オンラインシアター](https://morningwishing.github.io/city-arc-film-skills/?lang=ja)**（「50.5% アーク補助線」リアルタイム表示切替付き）が開きます。*

</div>

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep01">
        <img src="../assets/video_card_ep01.jpg" alt="EP01 青島" width="100%" />
      </a>
      <br />
      <strong>EP01 · 青島（Qingdao）</strong><br />
      <sub>赤い瓦と碧い海、夜明けの桟橋・回瀾閣</sub><br />
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep01">🎬 オンライン再生</a> ·
      <a href="https://morningwishing.github.io/city-arc-film-skills/videos/ep01_qingdao_1080p.mp4">📺 1080p 直リンク</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP01_Qingdao_20s33shots_16x9_Master.mp4">⬇️ 16:9 マスター</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP01_Qingdao_20s33shots_9x16_Vertical.mp4">📱 9:16 縦版</a>
    </td>
    <td width="50%" align="center">
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep02">
        <img src="../assets/video_card_ep02.jpg" alt="EP02 済南" width="100%" />
      </a>
      <br />
      <strong>EP02 · 済南（Jinan）</strong><br />
      <sub>泉の都・趵突泉の湧水と朝霧の大明湖</sub><br />
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep02">🎬 オンライン再生</a> ·
      <a href="https://morningwishing.github.io/city-arc-film-skills/videos/ep02_jinan_1080p.mp4">📺 1080p 直リンク</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP02_Jinan_20s33shots_16x9_Master.mp4">⬇️ 16:9 マスター</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP02_Jinan_20s33shots_9x16_Vertical.mp4">📱 9:16 縦版</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep03">
        <img src="../assets/video_card_ep03.jpg" alt="EP03 泰安・曲阜" width="100%" />
      </a>
      <br />
      <strong>EP03 · 泰安・曲阜（Tai'an &amp; Qufu）</strong><br />
      <sub>五岳独尊・泰山の雲海と千年礼楽の孔廟</sub><br />
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep03">🎬 オンライン再生</a> ·
      <a href="https://morningwishing.github.io/city-arc-film-skills/videos/ep03_taian_qufu_1080p.mp4">📺 1080p 直リンク</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP03_Taian_Qufu_20s33shots_16x9_Master.mp4">⬇️ 16:9 マスター</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP03_Taian_Qufu_20s33shots_9x16_Vertical.mp4">📱 9:16 縦版</a>
    </td>
    <td width="50%" align="center">
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep04">
        <img src="../assets/video_card_ep04.jpg" alt="EP04 煙台・威海" width="100%" />
      </a>
      <br />
      <strong>EP04 · 煙台・威海（Yantai &amp; Weihai）</strong><br />
      <sub>蓬莱閣の仙霧と千里の山海</sub><br />
      <a href="https://morningwishing.github.io/city-arc-film-skills/?lang=ja#ep04">🎬 オンライン再生</a> ·
      <a href="https://morningwishing.github.io/city-arc-film-skills/videos/ep04_yantai_weihai_1080p.mp4">📺 1080p 直リンク</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP04_Yantai_Weihai_20s33shots_16x9_Master.mp4">⬇️ 16:9 マスター</a> ·
      <a href="https://github.com/morningwishing/city-arc-film-skills/releases/download/v1.0.0/EP04_Yantai_Weihai_20s33shots_9x16_Vertical.mp4">📱 9:16 縦版</a>
    </td>
  </tr>
</table>

> 📢 **今後の公開予定**：現在、Douyin で先行公開済みの第 1〜4 話（青島〜煙台・威海）を掲載しています。残りの 14 都市（EP05–EP18：西安、蘇州、北京、重慶、杭州、上海、南京、成都、武漢、洛陽、泉州、敦煌など）も順次公開予定です。

---

## ✨ V5 品質ベンチマーク

![12都市統一書道カバーウォール](../assets/showcase_season2_12cities_covers.jpg)
![EP07西安 33カット非干渉バイリンガル字幕](../assets/showcase_ep07_xian_33shots_contact.jpg)

---

## 🧭 標準 8 ステージ・ゼロコストパイプライン

```mermaid
flowchart LR
    S1["1. 32名所スペック検証<br/>city_config_template.py --check"] --> S2["2. 初期設定<br/>bootstrap_assets.py + --init"]
    S2 --> S3["3. 余白ベース画像32枚 (¥0)<br/>Tier1 無料枠 / ComfyUI Qwen-Image 2.1"]
    S3 --> S4["4. 動画13本 I2V (¥0)<br/>ComfyUI Wan 2.2 14B 4-Step + 1080p"]
    S4 --> S5["5. CIE-Lab 放物線ロック<br/>Y=50.50% + 上部空シームレス拡張"]
    S5 --> S6["6. V5 480f レンダリング<br/>曲線バイリンガル字幕 + 2段階エンディング"]
    S6 --> S7["7. 6項目ハード品質ゲート<br/>qa_gates.json (all_pass=true)"]
    S7 --> S8["8. 書き出し＆書道カバー<br/>16:9 / 9:16 + 4比率カバー生成"]
```

---

## 🤖 インストール＆3 ステップクイックスタート

```bash
# Agent Skills インストール
npx skills add morningwishing/city-arc-film-skills
# または Codex / Claude Code プラグイン追加
codex plugin marketplace add https://github.com/morningwishing/city-arc-film-skills.git --ref main
codex plugin add city-arc-film@city-arc-film-skills

# ローカル環境構築 ＆ GPU不要の6ゲート一気通貫スモークテスト
git clone https://github.com/morningwishing/city-arc-film-skills.git
cd city-arc-film-skills
pip install -r requirements.txt
python scripts/bootstrap_assets.py --download-fonts --gen-guide-audio
python engine/zero_cost_media.py --self-test
python scripts/smoke_test_pipeline.py
```

---

## 🛡️ 6 項目の自動ハード品質ゲート（Hard QA Gates）

| ゲート | 検証項目 | 合格基準 |
| :--- | :--- | :--- |
| **Gate 1** | 音画同期精度 | 相互相関 `corr >= 0.995`、`\|lag_ms\| <= 1.0 ms`、再生時間 `20.000s ± 0.08s` |
| **Gate 2** | 33 カットフレーム精度 | 総フレーム数 `480f`、31 箇所ハードカット誤差 `max_cut_frame_err == 0` |
| **Gate 3** | CIE-Lab 放物線ロック | `median Y = 50.5% ± 0.3%`、`IQR <= 0.5%` |
| **Gate 4** | 長尺カットの滑らかさ | 全 9 長尺カット `mean_mae >= 0.25` かつ `near_zero_steps <= 3` |
| **Gate 5** | 字幕 WCAG コントラスト | 全カット＋2 段階エンディング（`f398`, `f436`）で `min_wcag >= 5.5` |
| **Gate 6** | 字幕ゼロ干渉チェック | `21×21` 膨張障害マップ `max_p95_edge <= 0.10` |

---

## 🙏 クレジット＆ライセンス

- **若木书舟（Ruomu Shuzhou / `ruomushuzhou`）** チームにより標準化・オープンソース公開。
- ビジュアル文法は **Claude Opus 5.5** へオマージュ、放物線自動ロックの発想は **[zahT3/china](https://github.com/zahT3/china)** を参考にしています。
- コード・ワークフロー・スキル定義は **[MIT License](../../LICENSE)** です。
