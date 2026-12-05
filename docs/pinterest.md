# Pinterest 投稿セット（ぽちゃん）

すべて無料。画像は1000×1500（2:3）で用意済み。
**リンク欄には、その回のYouTube ShortsのURLを必ず入れる**（これが流入経路になる）。
URLはYouTubeの動画ページ →「共有」→ リンクをコピー、で取得できる。

---

## アカウント設定（最初に1回だけ）

- 種類：**ビジネスアカウント**（無料）。既存の個人アカウントからも無料で切り替え可能
- プロフィール名：`Puddle Journey in Japan`
- プロフィール画像：`pochan_icon_800.png`
- 自己紹介：
  ```
  A tiny drop of water travelling through Japan.
  Rice terraces, old streets, rain and quiet places. New episode every Sunday on YouTube.
  ```
- ウェブサイト：YouTubeチャンネルのURL

## ボード（1つだけ作る）

- 名前：`Puddle Journey in Japan`
- 説明：
  ```
  A tiny drop of water travels through Japan — rice terraces, stone canals,
  old streets and rain. Hand-painted style animation, no words.
  ```

---

## ピン 1 — 京都の水路（キャラが見える絵）

- 画像：`pin_kyoto_canal.jpg`
- タイトル：
  ```
  A raindrop drifting through the canals of Kyoto
  ```
- 説明：
  ```
  A tiny drop of water travels through the old stone canals of Kyoto, carrying a
  red spider lily petal it picked up on the way. Hand-painted animation, no words —
  just the sound of the town after the rain.
  #Kyoto #Japan #ghibli #cozy #anime #JapanTravel
  ```
- リンク：第2話（京都）のShorts URL
- 代替テキスト：`A transparent drop of water with a red flower inside, floating in a stone canal between old wooden houses in Kyoto`

## ピン 2 — 京都・門（トンネルを抜けた瞬間）

- 画像：`pin_kyoto_gate.jpg`
- タイトル：
  ```
  Under the old stone bridges of Kyoto
  ```
- 説明：
  ```
  Where the canal passes under a stone bridge and opens onto a temple gate.
  One quiet minute in Kyoto, after a sun shower.
  #Kyoto #JapanTravel #ghibliaesthetic #rain #temple #anime
  ```
- リンク：第2話（京都）のShorts URL
- 代替テキスト：`A wooden temple gate seen from water level at the end of a stone canal in Kyoto`

## ピン 3 — 京都の俯瞰（検索向き・一番強い絵）

- 画像：`pin_kyoto_vista.jpg`
- タイトル：
  ```
  Kyoto rooftops after the rain
  ```
- 説明：
  ```
  Old tiled roofs, the river and the green mountains around Kyoto, seen from above
  after a sun shower. A frame from a short hand-painted animation.
  #Kyoto #Japan #JapanTravel #scenery #anime #cozy
  ```
- リンク：第2話（京都）のShorts URL
- 代替テキスト：`Aerial view of old Kyoto rooftops, a river and misted mountains`

## ピン 4 — 棚田の水路

- 画像：`pin_terrace_channel.jpg`
- タイトル：
  ```
  Rice terraces of Niigata in early summer
  ```
- 説明：
  ```
  Water running between flooded rice terraces in the mountains of Niigata, Japan.
  The paddies are filled with water for only a few weeks in late May.
  #Japan #ricefields #countryside #ghibli #JapanTravel #spring
  ```
- リンク：第1話（棚田）のShorts URL
- 代替テキスト：`A narrow stone irrigation channel running between flooded rice terraces in Japan`

## ピン 5 — 棚田の全景

- 画像：`pin_terrace_vista.jpg`
- タイトル：
  ```
  A valley of rice terraces in Japan
  ```
- 説明：
  ```
  Flooded rice terraces mirroring the sky in the mountains of Niigata, Japan.
  Hand-painted animation still.
  #Japan #ricefields #JapanTravel #scenery #cozy #countryside
  ```
- リンク：第1話（棚田）のShorts URL
- 代替テキスト：`A wide valley of flooded rice terraces reflecting the sky, with a village below`

## ピン 6 — 郡上八幡（第4話）

- 画像：`pochan_ep04_pin.jpg`（PC内の pochan/episodes/ep04/ にある）
- タイトル：
  ```
  The water town of Gujo Hachiman, Japan
  ```
- 説明：
  ```
  In Gujo Hachiman, a mountain town in Gifu, clear water runs through stone channels
  along every street, and people still wash vegetables in them. In early October the
  whole town smells of fragrant olive.
  #Japan #GujoHachiman #Gifu #JapanTravel #ghibli #cozy #autumn
  ```
- リンク：第4話（郡上八幡）のShorts URL
- 代替テキスト：`Stone water channels running along the streets of Gujo Hachiman, a mountain town in Japan`

---

## 投稿の運用

- **1日1〜2枚。** まとめて上げるより分散させたほうが露出が伸びる
- 新しい回を出すたびに、その回から**1〜2枚**切り出して追加する
- 切り出しコマンド：
  ```
  ffmpeg -ss <秒> -i final.mp4 -frames:v 1 \
  -vf "crop=1080:1620:0:216,scale=1000:1500" -q:v 1 pin.jpg
  ```
- 説明文の型：**1〜2文の情景 → 季節や土地の豆知識1文 → ハッシュタグ6個前後**
  （豆知識があると保存されやすい。例：彼岸花は1週間だけ、金木犀は10月初旬の1週間）

## 期待値

最初の2〜3週間はほぼ反応がない。検索で拾われ始めると数ヶ月〜数年流入が続く積み上げ型。
欧米比率が高い媒体なので、YouTubeの視聴者が日本に偏っている現状への対策として入れている。
