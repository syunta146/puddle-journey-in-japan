# ぽちゃん 第8話 プロンプト（浅草・浅草寺／イチョウの葉）

制作日: 2026-12-25（週次制作タスク）
舞台: 東京都台東区・浅草寺（夕方、年末。五重塔、宝蔵門の大提灯、常香炉、仲見世の屋根）
拾うもの: 黄色いイチョウの葉1枚
水の状態変化（新規）: 静止の場面で常香炉の煙に触れ、輪郭が霧のようにほどけ始める。蒸発時は煙に混じって五重塔の脇を上がっていく
冒頭字幕: Senso-ji Temple, Asakusa, Tokyo, Japan
コメント確認: 実施済み。行き先リクエストなし、第7話以降の新規コメントなし
参照画像 pochan_ref.png: リポジトリ内に無し（未使用）
生成手段: 動画生成はスケジュール実行の制限で未実施。5カットのキーフレーム静止画（episodes/ep08/check/）のみ生成済みで、これにカメラワークを付けた確認用ドラフト（アニメティック）を作成。S の確認待ち

色の方針: 第6話・第7話で雪が続いたため、雪景色にしない。冒頭1秒から、夕方の金色の光・提灯と五重塔の赤・イチョウの黄を同じ画面に入れる（第7話は淡い冒頭でフィードに流れなかった反省）。「snow」と書くと否定文でも雪が出るおそれがあるため、ショット本文では使わず「濡れた瓦」「濡れた石畳」と肯定文で書く。

## 構成（24秒・出来事は3秒に1回）

| 時間 | ショット | 出来事 |
|---|---|---|
| 0:00-0:02.5 | 1 | 金色の夕空と赤い五重塔を見上げる。お天気雨 |
| 0:02.5-0:06 | 2 | 瓦屋根を滑り落ち、軒先から参道へ |
| 0:06-0:09 | 3 | 宝蔵門の大提灯の下で暗転（7秒前後） |
| 0:09-0:11 | 3 | 抜けて本堂前が一気に開ける |
| 0:11-0:13 | 3 | 水たまりでイチョウの葉を拾う |
| 0:13-0:17 | 4 | 常香炉のそばで止まり、煙に触れて輪郭がほどける |
| 0:17-0:20 | 5 | 煙に混じって上がり始める。葉は石の上に残る |
| 0:20-0:24 | 5 | 五重塔の脇を上昇し、浅草の俯瞰で終わる |

## 前提ブロック（日本語・1通目）
`prompts/shorts-premise-ja.md` の原文をそのまま使用（文言変更なし）。

## 共通ブロック（各ショットに貼る・原文）

キャラ仕様・STYLE・NEGATIVE は原文のまま。差し替えたのは拾うもの（Resting LOW の項目）だけ。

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
- Resting LOW inside it, just above the waterline: one small yellow
  ginkgo leaf and a few grains of sand.
- It keeps a CONSTANT height above the water — it does not rise,
  sink, or change size. It is pushed gently from side to side and
  turns slowly.

STYLE: hand-painted Ghibli-style animation background art, gouache
and watercolour, soft warm light, fully animated, full-bleed image
filling the entire frame.

NEGATIVE: face, eyes, mouth, smile, expression, character, creature,
mascot, outline, white body, opaque, milky, slime, jelly, glass ball,
glossy sphere, 3D render, tall drop, teardrop shape, egg shape,
elongated, tadpole, leech, worm, growing larger, zooming in, large
subject, centred subject, close-up, fixed position on screen, static
camera, slow motion, still image, paper border, torn paper edge,
deckled edge, frame, vignette, text, watermark
```

貼り方の注意：
- ショット1は水滴が映らないので、STYLE と NEGATIVE だけを貼る
- ショット2・3は葉を拾う前から始まるので、Resting LOW の項目だけ次の行にする

```
- Resting LOW inside it, just above the waterline: a few grains of
  sand.
```

## ショット1（一人称・空を見上げる／0:00-0:02.5）

```
First-person point of view, at the surface of the water, looking
straight UP at the sky.

EXTREME UPWARD ANGLE — the camera lies flat ON the water, as if
floating on your back, looking up. The horizon sits at the VERY
BOTTOM of the frame; the sky fills most of the frame.

A sun shower over Senso-ji temple in Asakusa, Tokyo, on a late
December evening. Rain falls while the low setting sun shines
brightly through it; each raindrop is lit from behind and falls
toward the camera as a thin, bright, glittering golden line. A deep
golden-orange sky with large glowing clouds drifting across it.

STRONG COLOUR CONTRAST FROM THE VERY FIRST FRAME: vivid vermilion
red, bright ginkgo yellow and dark wet roof tiles against the golden
sky.

Around the rim of the view, seen FROM BELOW: the tall vermilion
five-storied pagoda rising on one side with its stacked eaves and
its spire, a branch of bright yellow ginkgo leaves reaching in from
the other side, a glowing round red paper lantern hanging from an
eave, and the dark wet roof tiles of the Nakamise shops along the
bottom.

Raindrops strike the water at camera level; ripples spread outward
across the very bottom of the frame.

The water is empty. Nothing floats in it. There is no character, no
creature. We ARE the water. The camera is locked, looking up.

MOTION: rain falls continuously, clouds drift, ginkgo leaves flutter,
the red lantern sways, ripples travel constantly across the surface.
Real-time speed.

[共通ブロックの STYLE と NEGATIVE のみ]

vertical 9:16, 7 seconds
```

## ショット2（三人称・瓦屋根を滑り落ちて参道へ／0:02.5-0:06）

```
A travelling shot riding a stream of rainwater down the wet tiled
roof of a Nakamise shop and onto the stone approach of Senso-ji
temple, Asakusa, Tokyo, late December evening, just after a sun
shower. Low golden sunlight, dark tiles and paving stones shining
with rain, red lanterns glowing.

CAMERA: the camera rides the water, moving CONTINUOUSLY FORWARD, low
at the water surface, looking ahead and slightly UP so the temple
beyond is visible. It slides quickly down the channel between two
rows of roof tiles, tips over the edge of the eave with the spilling
rainwater, lands on the wet stone approach with a small splash, and
keeps running forward along the paving. It never stops, never
reverses, never zooms.

THE JOURNEY — new scenery keeps entering the frame the whole time:
rows of curved dark roof tiles rushing past on both sides, a round
ornamental end tile at the eave, a string of small red paper
lanterns, a striped shop awning, a wooden shopfront with colourful
paper fans, a rack of spinning paper pinwheels, wet paving stones
scattered with yellow ginkgo leaves, and the great vermilion
Hozomon gate ahead with the five-storied pagoda beside it.

The drop travels inside the stream of rainwater the whole way, WIDE
and LOW even as the water spills over the eave.

[共通ブロック（Resting LOW は砂粒のみ）]

vertical 9:16, 7 seconds
```

## ショット3（山場・大提灯の下で暗転して抜ける／0:06-0:13、暗転は7秒前後）

```
Riding a fast stream of rainwater along the wet stone approach of
Senso-ji temple in Asakusa, straight toward the great vermilion
Hozomon gate. Its thick red pillars rise HIGH on both sides, towering
over the water, and an enormous red paper lantern hangs low overhead,
filling the top of the frame.

CAMERA: right at the water surface, rushing forward, looking ahead
and slightly up. The water ACCELERATES as it nears the gate.

Within the first second the stream passes UNDER the giant red lantern
and the frame goes DARK — deep shadow beneath the gate, only a bright
opening visible ahead — and then BURSTS OUT into golden evening
sunlight, where the whole temple courtyard suddenly opens up: the
sweeping roof of the Main Hall, the vermilion pagoda, and the glowing
sky.

THE JOURNEY — new scenery keeps entering the frame the whole time:
thick vermilion pillars, the black and gold rim beneath the giant red
lantern, dark wooden ceiling beams, the bright opening of the gate, a
bronze standing lantern, a tall ginkgo tree dropping yellow leaves,
the bronze incense burner trailing pale smoke, and the wide stone
steps of the Main Hall.

THEN: the stream runs into a shallow golden puddle on the paving. One
small bright yellow ginkgo leaf drifts across the water, touches the
drop, and slips inside it, coming to rest LOW in its clear body. The
drop stays small and off to one side; the courtyard fills the frame.

The current is not constant: fast, then rushing, then the sudden
bright opening, then a gentle drift across the puddle.

[共通ブロック（Resting LOW は砂粒のみ）]

vertical 9:16, 7 seconds
```

## ショット4（静止・常香炉の煙／0:13-0:17）

```
The current slows. The drop comes to rest in a shallow pool of
rainwater on a worn paving stone near the great bronze incense burner
of Senso-ji temple, small and off to one side of the lower frame, one
small yellow ginkgo leaf resting inside it. Behind it the courtyard
stretches out: the roofed incense burner with pale smoke pouring from
it, the vermilion five-storied pagoda, the Hozomon gate with its red
lanterns glowing, a yellow ginkgo tree, and the golden evening sky.
Low warm sunlight, the stone still dark with rain.

THE MOMENT:
The drop SPREADS OUT flat and low against the wet stone. All ripples
stop; the water around it goes completely still. A thin ribbon of
incense smoke drifts down across the stone and touches the drop.
Where the smoke touches it, its edge softens and begins to come
undone like mist, fine transparent wisps loosening from the rim and
mingling with the smoke. The rest of the drop stays clear and holds
its place. Its two dark specks sink a little deeper below the surface
and become blurred and faint. It tilts slowly BACK toward the way it
came, holds there for a moment, then settles level again.
Beyond it, the rainwater keeps running past along the stone approach,
going on without it.

CAMERA: the camera has stopped travelling. It rests, LOCKED and
completely still, at the level of the stone, looking out across the
temple courtyard. It does not move, pan, zoom, or approach the drop.

MOTION: only the landscape moves — incense smoke curls and drifts
without stopping, clouds glide, yellow ginkgo leaves fall, red
lanterns sway, the rainwater keeps running behind. The drop itself is
almost perfectly still except for its loosening edge. Real-time
speed.

[共通ブロック]

vertical 9:16, 6 seconds
```

## ショット5（煙に混じって蒸発・上昇・俯瞰／0:17-0:24）

```
Evening at Senso-ji temple in Asakusa, Tokyo. Low golden sunlight
shining through drifting incense smoke, red lanterns glowing. The wet
stone is drying pale where it was dark with rain.

THE MOMENT:
The drop is evaporating into the incense smoke. It grows thinner and
smaller, its edges unravelling into fine mist, until only a bright
wet outline remains on the stone. The small things it carried — the
yellow ginkgo leaf and the grains of sand — are LEFT BEHIND on the
dry stone. Its two small dark specks are the very last thing left;
they lift and rise slowly with the smoke, drifting up through the
golden sunlight beside the pagoda, growing faint, and dissolving into
the glowing sky.

CAMERA: starts low at the surface of the stone, then RISES slowly
and steadily into the air together with the smoke, climbing close
beside the five-storied pagoda, tilting to look down. The whole of
Asakusa opens out beneath. The higher it climbs the wider the view
becomes. The image grows brighter and hazier as it climbs, ending on
the wide view of Asakusa glowing in warm golden haze.

THE JOURNEY — new scenery keeps entering the frame as it climbs: the
yellow ginkgo leaf on the dry stone, the bronze incense burner, the
stacked vermilion eaves of the pagoda passing one after another, the
pagoda spire, the great tiled roof of the Main Hall, the Hozomon gate
with its red lanterns, the long twin rows of Nakamise shop roofs, and
the Sumida River shining beyond the rooftops of Tokyo.

The last thing visible on the temple ground is the single yellow
ginkgo leaf left on the dry stone, a tiny bright point far below.

NEGATIVE: static camera, locked shot, downward movement, descending
camera, face, eyes, mouth, smile, expression, character, creature,
mascot, outline, white body, opaque, milky, slime, jelly, glass ball,
glossy sphere, 3D render, tall drop, teardrop shape, egg shape,
elongated, tadpole, leech, worm, growing larger, zooming in, large
subject, centred subject, close-up, fixed position on screen, slow
motion, still image, paper border, torn paper edge, deckled edge,
frame, vignette, text, watermark

STYLE: hand-painted Ghibli-style animation background art, gouache
and watercolour, soft warm light, fully animated, full-bleed image
filling the entire frame.

vertical 9:16, 6 seconds
```

## 採否判定で見るところ
- 冒頭1秒に赤・黄・金色が揃っているか。雪や白っぽい画面になっていないか
- 暗転が完成尺の7秒前後に来るか（尺の指定は効かないので、編集で合わせる）
- 提灯に崩れた文字が出ていないか
- ショット4・5で、水滴が白い塊や煙の生き物に見えていないか。縦に伸びていないか
- 葉がショット3の途中で入り、ショット5で地面に残っているか
