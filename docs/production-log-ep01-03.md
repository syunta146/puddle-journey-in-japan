# ぽちゃん 制作履歴と決定事項（第1〜3話）

別チャットへの引き継ぎ用。映像生成・音・編集の「効いた設定」と「失敗の原因」をまとめたもの。
自動制作の運用ルールは `claude/pochan-automation.md`、各話の投稿セットは `claude/pochan-ep1-upload.md` / `ep2` を参照。

---

## 0. 実測データ（これが判断の根拠）

| | 第1話（棚田） | 第2話（京都・初版） | 第3話（京都・短縮版） |
|---|---|---|---|
| 尺 | 22.9秒 | 30.6秒 | 24.0秒 |
| 山場（トンネル）の位置 | 13秒 | 14.5秒 | **7秒** |
| 平均視聴時間 | 20秒 | 14秒 | **27秒** |
| 平均視聴率 | 87% | 46% | **115.5%（ループ）** |
| 終端の維持率 | 19% | 19% | **74%** |
| 再生回数 | 17 | 680 | 289 |
| 日本からの視聴 | — | 85% | 80%以上 |

**確定した法則**
- 尺は20〜25秒。30秒は明確に長すぎる（第2話は4〜11秒で維持率が111%→42%に崩落）
- 山場（暗転→開ける）は**7秒前後**に置く。14秒では遅すぎて、到達前に6割が離脱する
- **出来事が3秒に1回**ないと、その区間で落ちる。「水路を流れているだけ」は出来事ではない
- 冒頭の「空を見上げる（キャラが映らない）」カットは**問題ない**。維持率111〜181%で、むしろ機能している

---

## 1. 生成の運用ルール（守らないと壊れる）

1. **毎回まっさらなチャットで生成する。** 同じチャットに続けると、前の動画を「延長」してしまい、冒頭に前回の映像がそのまま残る（第1話で15〜18秒ぶん混入した）
2. **前提条件は日本語・短く。1通目で送り、「はい」とだけ返させてから本文を送る。** 前提と生成指示を同じメッセージに入れると前提が読み飛ばされる
3. **ショットのプロンプトは1通ずつ。** 長いプロンプトは後半が反映されない
4. **一度に1箇所だけ変える。** 2箇所変えると、直った箇所と壊れた箇所が同時に出て原因が分からなくなる（実際に何度も起きた）
5. **うまくいったブロックは文言を変えない。** 特に STYLE ブロックは第1話から一度も変えていない
6. **尺の指定は効かない。** 7秒と書いても10秒で出てくる。編集で切る前提で作る

---

## 2. うまくいったプロンプト（英語原文そのまま）

### 2-1. 前提条件（1通目・日本語）

```
日本の風景を見せる短編アニメーションを作っています。
これから5つのショットを順番に作ります。
以下は全ショット共通の絶対条件です。毎回必ず守ってください。

【生成方法】
・各ショットは必ず新規に生成してください。
  前に作った動画を延長・継続しないでください。
・縦型9:16。1本7秒。

【最重要】
・画面の主役は常に風景です。水滴は風景を見るための案内役で、
  主役ではありません。
・水滴は画面の隅に、ごく小さく置いてください。中央に置かない、
  アップにしない、画面の10%以上を占めない。
・水滴が映らないショットがあってもかまいません。

【水滴について】
・これは生き物ではありません。水そのものです。
・水面に盛り上がった、丸くてなだらかなドーム。てっぺんの中央に
  しずくのような小さな尖りがあります。平たく伸ばしたり、
  尻尾をつけたりしないでください。
・ほぼ完全に透明。背後にあるもの（石・水・空）と同じ色で、
  白や水色の塗りは一切ない。輪郭線もない。
  縁のわずかな光と、背後が歪んで見えることだけで存在が分かる。
・体のほとんどは水面下にあり、水面より上に出ているのはごく一部。
・中に小さな暗い点が2つ、並んで浮かんでいる。
  これは顔ではありません。水の中の粒です。
  点以外の線・模様・曲線は一切描かない。
・透明な体の中に、流されてきた途中で拾ったものが2〜3個
  漂っています。（季節のもの。第2話は赤い彼岸花の花びら、
  小さな黄色い落ち葉、細かい砂粒）
・動くときは形が変わる。伸びて、薄くなって、しずくに分かれて、
  また集まる。同じ形のまま移動しない。

【映像】
・手描きのジブリ風背景美術。ガッシュと水彩。柔らかい自然光。
・画面いっぱいに描画する。紙の縁や枠を一切入れない。
・カメラは止めない。常に動かす。静止画にしない。
・背景も常に動かす。草木が風で揺れ、雲が流れ、水面に波紋が走り、
  霧が動く。止まっている要素を作らない。
・実写風・3DCG風にしない。

【禁止】
顔、目、口、笑顔、表情、キャラクター、生き物、マスコット、
曲線、輪郭線、白い塗り、不透明、スライム、ゼリー、ガラス、
中央配置、大きい、アップ、紙の縁、枠、スローモーション、
静止画、文字

理解できたら「はい」とだけ答えてください。
その後、1本目のショットを指示します。
```

### 2-2. キャラクター仕様ブロック（最終形・これを各ショットに貼る）

第2〜3話で確定した記述。**`eyes` という単語を肯定文で使わない**のが最重要。

```
THE DROP: a small transparent drop of water riding the current in
the lower third of the frame, inset from the edges, entirely inside
the frame, never cut off by the edge.
- SHAPE: WIDE and LOW — its width is about TWICE its height. A low
  flat dome on the water, with only a tiny bump at the top centre.
  NOT tall, NOT a teardrop, NOT egg-shaped, NOT elongated.
- SIZE: no more than 8% of the frame height, about the size of a
  single stone in the wall. EXACTLY the same size from the first
  frame to the last. The camera never moves closer to it.
- Its body is the SAME COLOUR as whatever is behind it — no white
  fill, no pale blue fill, no outline. The stones are clearly
  visible through it.
- TWO SMALL DARK SPECKS sit side by side in the UPPER part of the
  drop, clearly visible, with nothing overlapping them.
- Resting LOW inside it, just above the waterline: a small torn
  petal of a red spider lily, a tiny yellow leaf, a few grains of
  sand.
- It keeps a CONSTANT height above the water — it does not rise,
  sink, or change size. It is pushed gently from side to side and
  turns slowly.
```

### 2-3. STYLE ブロック（第1話から一度も変えていない）

```
STYLE: hand-painted Ghibli-style animation background art, gouache
and watercolour, soft warm light, fully animated, full-bleed image
filling the entire frame.
```

固有名で弾かれた場合の代替：
`in the tradition of 1990s hand-painted Japanese cel animation background art`
（宮崎駿より **男鹿和雄**（背景美術）の名前のほうが通りやすい）

### 2-4. NEGATIVE（実際に起きた失敗だけを並べている）

```
NEGATIVE: face, eyes, mouth, smile, expression, character, creature,
mascot, outline, white body, opaque, milky, slime, jelly, glass ball,
glossy sphere, 3D render, tall drop, teardrop shape, egg shape,
elongated, tadpole, leech, worm, growing larger, zooming in, large
subject, centred subject, close-up, fixed position on screen, static
camera, slow motion, still image, paper border, torn paper edge,
deckled edge, frame, vignette, text, watermark
```

### 2-5. ショット1（一人称・空を見上げる）

```
First-person point of view, at the surface of the water, looking
straight UP at the sky.

EXTREME UPWARD ANGLE — the camera lies flat ON the water, as if
floating on your back, looking up. The horizon sits at the VERY
BOTTOM of the frame; the sky fills the upper 80%.

A sun shower over an old Kyoto lane in late September. Rain falls
while the sun shines brightly through it; each raindrop is lit from
behind by the sun and falls toward the camera as a thin, bright,
glittering line. Pale blue sky with large bright clouds drifting
across it. A faint rainbow near one edge of the frame.

Around the rim of the view, seen FROM BELOW: the dark grey tiled
roofs of wooden machiya houses leaning in from both sides, wooden
eaves, a paper lantern, electric wires crossing the narrow strip of
sky, and the tall stems of red spider lilies at the edge of a stone
canal.

Raindrops strike the water at camera level; ripples spread outward
across the very bottom of the frame.

The water is empty. Nothing floats in it. There is no character, no
creature. We ARE the water. The camera is locked, looking up.

MOTION: rain falls continuously, clouds drift, the lilies sway,
ripples travel constantly across the surface. Real-time speed.

vertical 9:16, 7 seconds
```

### 2-6. ショット2（三人称・流れる／新しい景色が次々に入る）

```
A travelling shot riding the current down a NARROW stone canal
between old wooden machiya houses in Kyoto, late September, just
after a sun shower. Bright wet sunlight, the stone dark with rain.

CAMERA: the camera rides the current, moving CONTINUOUSLY FORWARD,
low at the water surface, looking ahead and slightly UP so the world
above the canal walls is visible. It never stops, never reverses,
never zooms. The camera height stays constant.

THE JOURNEY — new scenery keeps entering the frame the whole time:
mossy stone walls sliding past on both sides, red spider lilies
leaning over the water, the wooden lattice of a machiya, a bamboo
fence, a stone lantern, a bicycle against a wall, laundry drying on
a pole above, and the grey tiled roofs and sky beyond.

[ここに 2-2 のキャラクター仕様ブロックを貼る]

vertical 9:16, 7 seconds
```

`THE JOURNEY` に**通過する物を7〜9個、具体名で列挙する**のが効く。抽象的に書くと同じ景色が続く。

### 2-7. ショット3（山場・暗転して抜ける）

```
Riding a fast current down the narrow stone canal in Kyoto. The
stone walls rise HIGH on both sides, towering over the water, so
almost nothing can be seen except the channel ahead and a strip of
sky above.

CAMERA: right at the water surface, rushing forward, looking ahead
and slightly up. The water ACCELERATES as the canal narrows.

The canal passes UNDER a low stone bridge and the frame goes DARK —
deep shadow, only a bright opening visible ahead — and then BURSTS
OUT into sunlight, where a wide temple precinct suddenly opens up: a
great wooden gate, raked gravel, tall pines, worn stone steps, and a
pagoda roof against green hills.

The current is not constant: fast, then rushing, then the sudden
bright opening.

[キャラクター仕様ブロック]

vertical 9:16, 7 seconds
```

**成功の実測値**：明るさが 102 → 22 → 19 → 52 → 187 と変化した（暗転と解放が数値ではっきり出た）。第2話も 35 → 16 → 153。再現性がある。

### 2-8. ショット4（静止・哀愁。カメラもここだけ止める）

```
The current slows. The drop comes to rest in a shallow pool of
rainwater on a worn stone step at the edge of the temple grounds,
small and off to one side of the lower frame. Behind it the precinct
stretches out: the wooden gate, raked gravel, tall pines, a stone
lantern, the grey tiled roofs of the old town beyond, and the green
hills in the distance. Early afternoon, strong sun, the stone still
dark with rain.

THE MOMENT:
The drop SPREADS OUT flat and low against the wet stone. All ripples
stop; the water around it goes completely still. Its two dark specks
sink a little deeper below the surface and become blurred and faint.
It tilts slowly BACK toward the way it came, holds there for a
moment, then settles level again.
Beyond it, the water keeps running past in the stone canal, going on
without it.

CAMERA: the camera has stopped travelling. It rests, LOCKED and
completely still, at the level of the stone, looking out across the
temple grounds. It does not move, pan, zoom, or approach the drop.

MOTION: only the landscape moves — the pines sway, clouds drift, the
water keeps running in the canal behind, red spider lilies nod in the
wind. The drop itself is almost perfectly still. Real-time speed.

vertical 9:16, 6 seconds
```

最後の一文（`the water keeps running past ... going on without it`）が哀愁の正体。
**カメラを止めると静止画になりがちなので、MOTION 行で「何が動くか」を必ず列挙する。**

### 2-9. ショット5（蒸発・上昇。景色の最大の見せ場）

```
Early afternoon at the temple in Kyoto. Strong sunlight, heat
shimmer above the stone. The wet stone is drying pale where it was
dark with rain.

THE MOMENT:
The drop is evaporating. It grows thinner and smaller, its edges
receding, until only a bright wet outline remains on the stone. The
small things it carried — the red spider lily petal, the yellow
leaf, the grains of sand — are LEFT BEHIND on the dry stone. Its two
small dark specks are the very last thing left; they lift and rise
slowly with the steam, drifting up through the sunlight, growing
faint, and dissolving into the bright sky.

CAMERA: starts low at the surface of the stone, then RISES slowly
and steadily into the air, tilting to look down. The whole city
opens out beneath: the temple roofs and gate, the pines, the grey
tiled roofs of the old town, the stone canal winding between the
houses, the river, and the green mountains ringing Kyoto. The higher
it climbs the wider the view becomes. The image grows brighter and
hazier as it climbs and dissolves into the white sky.

The last thing visible on the ground is the small pile of things
left on the dry stone.

NEGATIVE: static camera, locked shot, downward movement, descending
camera, [以下共通]

vertical 9:16, 6 seconds
```

**2話とも一発で成功。**上昇＋俯瞰は生成AIが得意。地面すれすれで引っぱるほど効く。

---

## 3. 失敗したプロンプトと原因

| 書いた言葉 | 起きたこと | 直し方 |
|---|---|---|
| `two black dots for eyes` | **口が描かれる。**「目」と書くとモデルが「顔」と認識し、口を補完する。`NO mouth` を何度書いても勝てない | `TWO TINY DARK SPECKS ... like two small dark grains suspended in the water` と書き、`eyes` を肯定文から完全に排除する |
| `LOW and WIDE` （輪郭線ありの状態で） | 平たい**ナメクジ／ヒル**になった | 透明化とセットにする。`slug, worm, caterpillar, tadpole, leech` をNEGATIVEへ |
| `thin film of water spread flat` | 同上。「膜」は細長さを誘発 | `compact rounded patch` / `wide and low dome, width about TWICE its height` と**比率を数字で**書く |
| `the specks sit in the UPPER part` （単独で） | 上に余白を作ろうとして**縦長のしずく型**になった | `SHAPE: width about TWICE its height` を同時に書いて高さを固定する |
| `transparent` | 効かない。乳白色の不透明なドームになる | `the SAME COLOUR as whatever is behind it` `no white fill, no pale blue fill, no solid paint` `visible only by a thin bright line at its edge and the distortion of what is seen through it` と**色と見え方で**定義する |
| `gouache and watercolor on paper` | **破れた紙の縁**が画面四辺に出る | `on paper` を削り、`full-bleed image filling the entire frame` を追加。NEGATIVEに `paper border, torn paper edge, deckled edge` |
| `it bobs with the flow` | 上下の浮き沈みが激しく、船酔いのような見え方に | `keeps a CONSTANT height above the water. It does NOT rise or sink` |
| `the camera does not move` （全ショットに適用） | **景色が変わらず、20秒間同じ画。**「散策」にならない | 固定するのは型のショット（1と4）だけ。移動ショットは `rides the current, moving CONTINUOUSLY FORWARD` |
| `perfectly still` + `locked camera` + `painted on paper` | 三重に「止まれ」と指示したことになり、**ほぼ静止画**が出てくる | `MOTION:` ブロックで動くものを列挙（稲、雲、波紋、霧、トンボ） |
| キャラ記述を一度に全面改訂 | 直った箇所と壊れた箇所が同時に出て、原因が特定できなくなった | **1回に1箇所だけ** |
| 100行近い英語プロンプト | 後半（カメラ・シーン）がほぼ無視され、画風だけ反映された | 前提は日本語で短く別送。生成指示は20〜40行 |
| `8 seconds` などの尺指定 | 守られない。10秒や40秒で出てくる | 編集で切る前提にする |
| 前のチャットに続けて生成 | 冒頭に前回の映像（棚田の静止画）が毎回15〜18秒ぶん付く | **新規チャット。** これで紙の縁も同時に消えた |
| 歌舞伎町（夜の繁華街） | 昼にすると「ただの商店街」になり、夜にすると実写チャンネルに勝てない。しかも「乾いて蒸発する」設定が成立しない | 自然・水路・日常の風景へ。舞台は「水が流れる道筋があるか」で選ぶ |

---

## 4. 音で決めたこと

### 方針
- **環境音が主役。音楽は下に敷くだけ。**
- **足音は残す**（前景に置く）。これがあると「実在する通り」に聞こえる
- **水の動く音は控えめ。** 初期の生成では周囲より15dB突出していた。6〜8dB下げる
- 音楽は**冒頭から鳴らさない**。最初の2〜3秒は環境音だけ
- ジャンルは**日本の環境音楽**（吉村弘・芦川聡の系統）。ボーカル・ドラム・リズムなし
- 編成：エレクトリックピアノ、柔らかいシンセパッド、りん。京都回は**箏の単音を2〜3回だけ**（旋律は弾かせない）
- **City Popは使わない**（夜の繁華街回の特別な札として温存）

### 構成（3回だけ鳴らす）
同じ短いモチーフを、規模だけ変えて3回。新しい旋律を足さない。

| 位置 | 内容 |
|---|---|
| 0:00〜0:02.5 | **完全な無音** |
| 0:02.5 | りんを1つ → モチーフ1回目（小さく） |
| トンネル区間 | ローパスでこもらせ、音量も下げる |
| 抜けた瞬間 | **モチーフ2回目＝頂点**（和音を広げる／箏を1音） |
| 静止の区間 | **完全な無音**（4秒前後） |
| 蒸発・上昇 | モチーフ3回目（最も広い和音）→ 最後3秒でフェードアウト |

**2つの無音が要。** 映像で波紋が止まる瞬間と、音楽が止まる瞬間を合わせる。
第2話では、環境音自体もその区間で -44dB まで落ちていて、3つが同時に静まった。

### ラウドネス
- 環境音のみの素材は **-28〜-30 LUFS** と小さい。そのままでは他の動画から流れてきた視聴者に「音が鳴っていない」と感じられる
- **最終書き出しは -14 LUFS / -1 dBTP**
- 音楽トラックは環境音より一段下。`volume=0.09` 前後（生成音源が -10 LUFS と大きいため、約25dB下げる計算）

---

## 5. 編集で決めたこと

### 尺と構成の型（第3話で検証済み）

```
0:00-0:02.5  空を見上げる（一人称・キャラなし）
0:02.5-0:06  しずくが現れて流れ出す
0:06-0:07    最初の小さな出来事（段差・波紋など）
0:07-0:10    トンネル暗転 → 抜けて景色が開く  ← 山場はここ
0:10-0:13    新しい景色。何かが横切る
0:13-0:17    止まる（静止・無音）
0:17-0:23    蒸発 → 上昇 → 全景
合計 23〜24秒
```

- 生成は各ショット7〜10秒で出てくるので、**良い部分だけを4〜6秒に切り出して繋ぐ**
- **中だるみは容赦なく切る。** 第2話は「水路を流れるだけ」の7秒を削って30.6秒→23.1秒にしただけで、平均視聴率が46%→115.5%になった
- 生成物の冒頭1〜2秒は破綻しやすい（横線・光のアーティファクト）。頭を0.5〜2秒トリムする

### ffmpeg コマンド

中だるみを切る（例：5.5〜12.5秒を削除）
```
ffmpeg -i in.mp4 -filter_complex \
"[0:v]trim=0:5.5,setpts=PTS-STARTPTS[v1];[0:a]atrim=0:5.5,asetpts=PTS-STARTPTS[a1];\
 [0:v]trim=12.5,setpts=PTS-STARTPTS[v2];[0:a]atrim=12.5,asetpts=PTS-STARTPTS[a2];\
 [v1][a1][v2][a2]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" out.mp4
```

音楽を環境音の下に敷く
```
ffmpeg -i video.mp4 -i music.wav -filter_complex \
"[1:a]volume=0.09,afade=t=out:st=21:d=3[m];\
 [0:a][m]amix=inputs=2:duration=first:normalize=0[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k mixed.mp4
```

最終のラウドネス調整（映像は再エンコードしない）
```
ffmpeg -i mixed.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 \
-c:v copy -c:a aac -b:a 192k final.mp4
```

サムネイル切り出し（俯瞰のコマ。彩度を少し上げる）
```
ffmpeg -ss 28.4 -i final.mp4 -frames:v 1 \
-vf "eq=contrast=1.08:saturation=1.12:brightness=-0.02" -q:v 1 thumb.jpg
```

Pinterest用（1000x1500・2:3に中央やや上でクロップ）
```
ffmpeg -ss 28.4 -i final.mp4 -frames:v 1 \
-vf "crop=1080:1620:0:216,scale=1000:1500" -q:v 1 pin.jpg
```

### 品質チェック（生成物を採用する前に毎回見る）
1. 口・眉・顔が出ていないか
2. 体が不透明・乳白色になっていないか（背後の石が透けているか）
3. 紙の縁・枠が出ていないか
4. カメラが動いているか（移動ショットの場合）
5. キャラが画面中央・大きすぎになっていないか
6. 尺の中で大きさが変わっていないか

**1つでも該当したら採用せず作り直す。この選別だけは自動化しない。**

---

## 6. BGMの作り方

### 6-1. 第1〜3話で実際にやったこと
Geminiに生成させた音源を、**ffmpegで切り貼りして構成を作った。**
指定した構成（尺・無音・モチーフ3回）は**一度も守られなかった**。62秒の汎用アンビエントが返ってきたので、
音量プロファイルを測って「曲が開く瞬間」を探し、そこが映像の山場に来るようオフセットして使った。

- 曲の開始位置をずらす：`-ss 9.5` のように、盛り上がりが映像の山場に合う位置から切り出す
- 無音区間は `anullsrc` を挟んで作る
- トンネル区間は `lowpass=f=700` でこもらせる
- 区間ごとに `volume` を変え、`concat` で繋ぐ

**教訓：音楽生成AIに秒単位の構成は指示できない。素材として受け取り、構成は編集で作る。**

### 6-2. Pythonで直接作る（`pochan_bgm.py`）
外部サービスに頼らず、**映像の尺にぴったり合ったBGMを生成する**スクリプトを用意した（numpyのみで動作、テスト済み）。

```
python pochan_bgm.py bgm.wav --duration 24 --tunnel 7 9.8 --pause 13 17
```

- ヨナ抜き音階のモチーフを3回鳴らす（小 → 頂点 → 最大）
- エレピはFM合成、りんは倍音を重ねた減衰音、パッドはデチューンした正弦波
- トンネル区間はローパス、静止区間は完全な無音、最後3秒フェードアウト
- 出力を測ると設計どおり：0〜2.5秒 無音 / 7〜9.8秒 -35〜-42dB / 10秒 -18dB / 13〜17秒 無音 / 17〜20秒 -18dB

**利点**：秒数を引数で指定でき、映像に完全同期する。著作権の曖昧さがない（人が書いた旋律と構成）。
**欠点**：音色が素朴。生成AIの音源ほど豊かではない。

**推奨**：まずこのスクリプトで尺ぴったりの仮BGMを作り、余裕があればそれを参考に生成AIで差し替える。

---

## 7. まだ決めていないこと・次に試すこと

### 優先度：高
- **海外比率が上がらない**（日本80〜85%）。動画の言語を英語（アメリカ）に変更済みだが、効果が出るのは数本先
  - 次にやる：説明欄の**日本語訳を外す**か判断／コメント返信を**英語**にする／投稿時間を**日本時間の月曜朝10〜12時**（＝米国の日曜夜）に変更
  - YouTube外からの流入：**Pinterest**（1000x1500の画像＋YouTubeリンク／1日1〜2枚）、Reddit（r/CozyPlaces など。自己宣伝ルール要確認）、TikTok
- **第4話のロケーション未定。** 型は確定しているので、場所と「拾うもの（季節）」だけ決めれば作れる

### 優先度：中
- **「長くても短くても同じ循環」というコメントを既にもらっている。** 循環は仕様だが、飽きへの対策として**水の状態変化（霧・雪・雨粒・タイヤに付いて運ばれる）**をまだ一度も使っていない。第4話か第5話で1つ使う
- **キャラのサイズが指定（画面高さの8%）より大きい**（実測15〜20%）。繋いで見ると気にならないので保留中
- **てっぺんの尖り**は出ているが弱い。IP化（グッズ・商標）を考えるとシルエットの identity になるので、いずれ強化する
- **音楽の一貫性。** 第1話と第2話で別々の生成音源を使っているため、シリーズとしての統一感がない。`pochan_bgm.py` に寄せれば解決する

### 優先度：低 / 将来
- 3時間の作業用動画（ループ映像＋30〜40分のオリジナル楽曲）。視聴時間の効率が最も良い
- 24時間ライブ配信（ライブの視聴時間はYPPの4,000時間にカウントされる。同時視聴7人で約24日で到達する計算）
- 8〜10分の本編（1ロケーション長回し型）
- 物販：ぬいぐるみはクラウドファンディングで受注してから製造。商標は第28類（おもちゃ）を検討
- 収益化：2027年2月1日から新規申請は8,000時間／2,000万Shorts再生に倍増する

### 取っておくカード（まだ使っていない）
- **誰かに気づかれる回**（猫・子供）。シリーズ終盤まで使わない
- **夜の繁華街回**（City Pop を劇中音として使う特別回）

---

## 8. 世界のルール（変えない設定）

- ぽちゃんは水そのもの。歩けない、しゃべれない、水から出られない、浅い水にしかいられない
- 人間には気づかれない（動物には見えている、という抜け道あり）
- 晴れると乾いて空にのぼり、別の場所に降る ＝ それが移動手段
- 好奇心がある。流されるのを楽しんでいるが、行き先を選べないことへの哀愁もある
- 話の中の移動は小さく（数メートル）、話と話の間の移動は大きい（蒸発して別の県へ）
- 視点：**空を見るときだけ一人称**、散策は三人称
- 毎話の始まりは雨、終わりは蒸発。真ん中だけが毎回違う
- 拾ったものは蒸発後、地面に残される
