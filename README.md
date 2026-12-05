# Puddle Journey in Japan — プロジェクト引き継ぎ資料 / Handover Pack

YouTube チャンネル **[Puddle Journey in Japan](https://www.youtube.com/@PuddleJourneyinJapan)**（主役：**ぽちゃん / Pochan** — 日本を旅する小さな透明な水のしずく）の、
企画・世界観・プロンプト・制作手順・実測データ・運用ルールをすべて集めたリポジトリです。

This repository is the complete handover pack for the YouTube channel **Puddle Journey in Japan**:
concept, world rules, the exact prompts that work, the ffmpeg/Python production pipeline,
measured retention data, and the operating rules. Most documents are in Japanese, as written by
the channel's owner (referred to as **S**); this README summarises them in English.

> **読む順番 / Read in this order**
> 1. この README（全体像）
> 2. [`HANDOFF.md`](HANDOFF.md) — 新しいエージェントが最初にやること・絶対に守ること
> 3. [`docs/concept-and-world.md`](docs/concept-and-world.md) — 変えてはいけない設定
> 4. [`docs/production-log-ep01-03.md`](docs/production-log-ep01-03.md) — **最重要**。効いたプロンプト原文・失敗の原因・音・編集
> 5. [`OPEN-TASKS.md`](OPEN-TASKS.md) — 未決定事項と次の一手

---

## 1. チャンネルの基本情報 / Channel facts

| 項目 | 値 |
|---|---|
| チャンネル名 | Puddle Journey in Japan |
| ハンドル | `@PuddleJourneyinJapan` |
| チャンネルID | `UCd_MH1A24lVXU-tE-fU5aAw` |
| 使用言語の設定 | 英語（アメリカ） ← 海外のショートフィードに乗せるため |
| 投稿頻度 | Shorts 週1本（日曜 朝8〜10時 JST） |
| 形式 | Shorts：20〜25秒 / 1080x1920。横動画：16:9 / 1920x1080 / 最長1時間 |
| カテゴリ | 映画とアニメ |
| 外部展開 | Pinterest（アカウント `syunta_colon` / ボード `Japanese Journey`） |

### 公開済み
| 回 | 舞台 | 尺 | URL |
|---|---|---|---|
| 第1話 | 新潟の棚田 | 22.9秒 | https://www.youtube.com/shorts/EzYQhJuedxs |
| 第2話 | 京都（初版） | 30.6秒 | https://www.youtube.com/shorts/1Wk5RWUm8jc |
| 第3話 | 京都（第2話の短縮版） | 24.0秒 | https://www.youtube.com/shorts/dwuqteE30P4 |
| 第4話 | 郡上八幡・金木犀 | 23.5秒 | https://www.youtube.com/shorts/Posc5mTeA5U |
| 第5話 | 新幹線と富士山・コスモス | 25秒 | https://www.youtube.com/shorts/wjjjpckiYsM |
| 横動画1 | 雨の新幹線から見る富士山（1時間） | 60分6秒 | https://youtu.be/dt-izoHJHY8 |

---

## 2. 目標 / Goal

- **2027年1月31日まで**に YouTube パートナープログラム（YPP）の現行条件に到達する
  - 登録者1,000人 ＋ 長尺の総再生時間4,000時間（または Shorts 90日で1,000万回）
  - **2027年2月1日**から新規申込の条件が倍（8,000時間 / 2,000万回）になるため、それまでに入りたい
- **海外視聴者の比率を上げる**。これが最大の課題（第2〜3話の時点で視聴の80〜85%が日本から）
- 将来：ぽちゃんのIP化・物販

---

## 3. 作品の核 / The concept in one paragraph

ぽちゃんは小さな水のしずく。**人間からは見えないほど小さく**、歩けないし行き先も選べない。
水が流れるほうへ流れていくだけ。それでも好奇心があって、日本の町や自然を見ていく。
晴れると蒸発して空にのぼり、どこか遠くにまた降る。この**水の循環**がシリーズの構造そのもの
（だから舞台は「水の名所」に限らない。雨はどこにでも降る）。

**主役は景色。ぽちゃんは、景色を見に行く理由。** カメラはぽちゃんを追わない。

Pochan is a drop of water too small for any human to notice. It cannot walk and cannot
choose where to go — it only goes where the water goes. When the sun comes out it
evaporates, rises, and falls again somewhere far away. That water cycle *is* the format:
any town in Japan works, because rain falls everywhere.
**The scenery is the star; Pochan is the reason to go and look at it.** The camera never follows the character.

詳細（キャラ仕様・世界のルール・やってはいけない描写）→ [`docs/concept-and-world.md`](docs/concept-and-world.md)

---

## 4. 実測データで確定した法則 / Rules proven by the numbers

| | 第1話 | 第2話（30.6秒） | 第3話（24秒に短縮） |
|---|---|---|---|
| 山場（トンネル）の位置 | 13秒 | 14.5秒 | **7秒** |
| 平均視聴時間 | 20秒 | 14秒 | **27秒** |
| 平均視聴率 | 87% | 46% | **115.5%（ループしている）** |
| 終端の維持率 | 19% | 19% | **74%** |
| 再生回数 | 17 | 680 | 289 |

1. **尺は20〜25秒。** 30秒は明確に長い（第2話は4〜11秒で維持率が111%→42%に崩落した）
2. **山場（暗転→抜ける）は7秒前後に置く。** 14秒では6割が到達前に離脱する
3. **出来事が3秒に1回**必要。「水路を流れているだけ」は出来事ではない
4. 冒頭の「空を見上げる（キャラが映らない）」カットは**問題ない**（維持率111〜181%）
5. **1話につきアップロードは1回だけ。** 第4話で重複アップロードしたらショートフィードへの配信が止まった（表示0回）

---

## 5. 制作パイプライン / Pipeline

```
企画（舞台＋拾うもの）
  ↓
プロンプト（日本語の前提ブロック → 英語のショット1〜5）        ← prompts/, docs/production-log-ep01-03.md §2
  ↓
Google Flow で生成（Omni 1.1 Flash / Veo 3.1 Fast・8秒×2本）  ← 生成の運用ルール §1 を必ず守る
  ↓
採否判定 → ffmpeg で切り出し・連結（20〜25秒）                 ← §5 編集
  ↓
BGM を Python で合成（tools/pochan_bgm.py）                   ← §6
  ↓
投稿セット（タイトル・説明・固定コメント・サムネ）             ← episodes/*.md
  ↓
S が確認 → アップロード（1回だけ）→ Pinterest に1〜2枚
```

横動画（1時間）は別パイプライン：`tools/lf01_prompts.py`（プロンプト生成）→ `tools/lf_build.py`（18本のクリップを
クロスフェードで1時間にランダム連結）→ `tools/lf_ambient3.py`（雨・走行音・BGMを numpy で合成）。
詳細は [`episodes/lf01-upload.md`](episodes/lf01-upload.md)。

---

## 6. ファイル一覧 / What's in here

```
HANDOFF.md                        新しいエージェントへの指示（最初に読む）
OPEN-TASKS.md                     未決定事項・次に試すこと
docs/
  concept-and-world.md            キャラ仕様・世界のルール・NGリスト
  production-log-ep01-03.md       ★効いたプロンプト原文・失敗13例・音・編集・BGM（第1〜3話）
  roadmap.md                      2026年10月〜2027年1月の計画
  automation.md                   自動制作の設定と確認ルール（週1回の定期タスク用プロンプト付き）
  pinterest.md                    ピン7枚の文面・投稿手順・実績
prompts/
  shorts-premise-ja.md            Shorts：1通目に送る日本語の前提ブロック
  shorts-shots-en.md              Shorts：ショット1〜5の英語プロンプト原文
episodes/
  ep01-upload.md 〜 ep05-upload.md  各話の投稿セットと制作メモ
  lf01-upload.md                  横動画1本目（1時間）
tools/
  pochan_bgm.py                   Shorts用BGM生成（numpyのみ・権利クリーン）
  lf01_prompts.py                 横動画のプロンプト一式を生成
  lf_build.py                     クリップを1時間の映像に組み立て（ffmpeg）
  lf_ambient3.py                  横動画の環境音 v3（雨を粒の集まりとして合成）
```

---

## 7. 使い方の例 / Quick start

```bash
# Shorts 用のBGM（23秒、7〜9.8秒をトンネル＝ローパス、13〜17秒を無音）
python3 tools/pochan_bgm.py out.wav --duration 24 --tunnel 7 9.8 --pause 13 17

# 横動画の環境音（1時間・やわらかい雨・走行音強め）
python3 tools/lf_ambient3.py amb3.wav --duration 3620 --variant soft --train 1.3

# 横動画の映像（クリップは c1A_1.mp4 のような命名）
python3 tools/lf_build.py --clips CLIPDIR --work WORKDIR --plan   # 並びを確認
python3 tools/lf_build.py --clips CLIPDIR --work WORKDIR          # 書き出し
```

依存：`ffmpeg`、Python 3 に `numpy`（`lf_ambient3.py` は `scipy` も）。
