# ぽちゃん 第9話 プロンプト（宮島・厳島神社／椿の花びら）

制作日: 2027-01-01（週次制作タスク）
舞台: 広島県廿日市市・宮島（厳島）の厳島神社（元日の朝、海に立つ大鳥居、朱塗りの回廊、瀬戸内海）
拾うもの: 赤い椿の花びら1枚（1月に咲く）
水の状態変化（新規）: 静止の場面で海霧の帯が触れ、輪郭が霧と地続きになってほどける。蒸発時は霧が晴れ上がるのと一緒に大鳥居の脇をのぼっていく
冒頭字幕: Itsukushima Shrine, Miyajima, Japan
コメント確認: 実施済み（2027-01-01、yumura.puddle@gmail.com で YouTube Studio を閲覧のみ）。行き先リクエストなし、第8話以降の新規コメントなし
参照画像 pochan_ref.png: リポジトリ内に無し（未使用）
生成手段: 本生成は未実施。Claude Code は VM 上にバイナリが無く、再インストール承認（2026-12-30 に確認、未回答）が無いため入れていない。スケジュール実行では実映像生成が制限される既知の制約もあるため、今回はプロンプト・投稿セット・BGM までのドラフトとし、実生成は S のチャットでの一言を待つ

色の方針: 第7話の淡い冒頭でフィードに流れなかった反省から、冒頭1秒に朱色の大鳥居・深い青緑の海・金色の朝日・赤い椿を同時に入れる。霧は白一色の画面にせず、青緑の海の上に細い帯としてだけ出す（第6話の湯気、第8話の煙と区別し、「海そのものが霧になる」見え方にする）。

## 構成（24秒・出来事は3秒に1回）

| 時間 | ショット | 出来事 |
|---|---|---|
| 0:00-0:02.5 | 1 | 金色の朝空と朱の大鳥居を見上げる。お天気雨 |
| 0:02.5-0:06 | 2 | 神社の屋根から回廊の脇を滑り落ち、海際へ |
| 0:06-0:09 | 3 | 回廊の下（桟橋の陰）で暗転（7秒前後） |
| 0:09-0:11 | 3 | 抜けて大鳥居と海が一気に開ける |
| 0:11-0:13 | 3 | 潮だまりで椿の花びらを拾う |
| 0:13-0:17 | 4 | 石の上で止まり、海霧の帯に触れて輪郭がほどける |
| 0:17-0:20 | 5 | 霧と一緒に上がり始める。花びらは石の上に残る |
| 0:20-0:24 | 5 | 大鳥居の脇を上昇し、宮島と瀬戸内海の俯瞰で終わる |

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
- Resting LOW inside it, just above the waterline: one small red
  camellia petal and a few grains of sand.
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
- ショット2・3は花びらを拾う前から始まるので、Resting LOW の項目だけ次の行にする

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

A sun shower over Itsukushima Shrine on Miyajima island, Japan, on
a New Year morning. Rain falls while the low morning sun shines
brightly through it; each raindrop is lit from behind and falls
toward the camera as a thin, bright, glittering golden line. A deep
golden-blue morning sky with large glowing clouds drifting across it.

STRONG COLOUR CONTRAST FROM THE VERY FIRST FRAME: vivid vermilion
red, deep teal sea, bright camellia red and golden morning light.

Around the rim of the view, seen FROM BELOW: the enormous vermilion
floating torii gate rising out of the sea on one side, its great
pillars and double top beam against the sky, a branch of red camellia
flowers reaching in from the other side, the curved vermilion roof
and hanging bronze lanterns of the shrine corridor, and dark green
pine branches along the bottom.

Raindrops strike the water at camera level; ripples spread outward
across the very bottom of the frame.

The water is empty. Nothing floats in it. There is no character, no
creature. We ARE the water. The camera is locked, looking up.

MOTION: rain falls continuously, clouds drift, camellia leaves
flutter, bronze lanterns sway, ripples travel constantly across the
surface. Real-time speed.

[共通ブロックの STYLE と NEGATIVE のみ]

vertical 9:16, 7 seconds
```

## ショット2（三人称・屋根から回廊の脇を滑り落ちて海際へ／0:02.5-0:06）

```
A travelling shot riding a stream of rainwater down the wet curved
roof of Itsukushima Shrine and along the edge of its vermilion
corridor above the sea, Miyajima, Japan, New Year morning, just
after a sun shower. Low golden sunlight, vermilion lacquer and dark
roof tiles shining with rain, the teal sea glittering beside the
corridor.

CAMERA: the camera rides the water, moving CONTINUOUSLY FORWARD, low
at the water surface, looking ahead and slightly UP so the shrine and
the sea beyond are visible. It slides quickly down the channel
between two rows of roof tiles, tips over the eave with the spilling
rainwater, lands on the wet wooden boards of the corridor with a
small splash, and keeps running forward along the boards toward the
sea. It never stops, never reverses, never zooms.

THE JOURNEY — new scenery keeps entering the frame the whole time:
rows of curved dark roof tiles rushing past on both sides, a round
ornamental end tile at the eave, vermilion corridor pillars, hanging
bronze lanterns, a stone lantern, a red camellia bush in full bloom,
a small deer standing far away on the shore not looking at the
water, wet wooden boards scattered with red camellia petals, and the
great vermilion floating torii gate ahead standing in the sea.

The drop travels inside the stream of rainwater the whole way, WIDE
and LOW even as the water spills over the eave.

[共通ブロック（Resting LOW は砂粒のみ）]

vertical 9:16, 7 seconds
```

## ショット3（山場・回廊の下で暗転して抜ける／0:06-0:13、暗転は7秒前後）

```
Riding a fast stream of rainwater along the wet boards of
Itsukushima Shrine, straight toward the opening where the corridor
passes over the sea. Vermilion pillars rise HIGH on both sides,
towering over the water, and the dark underside of the corridor roof
fills the top of the frame.

CAMERA: right at the water surface, rushing forward, looking ahead
and slightly up. The water ACCELERATES as it nears the opening.

Within the first second the stream passes UNDER the dark pier
structure of the corridor and the frame goes DARK — deep shadow
beneath the boards, only a bright opening visible ahead — and then
BURSTS OUT into golden morning sunlight, where the whole sea suddenly
opens up: the enormous vermilion floating torii gate standing in the
teal water, green island hills, and the glowing sky.

THE JOURNEY — new scenery keeps entering the frame the whole time:
thick vermilion pillars, dark wooden beams overhead, hanging bronze
lanterns, the bright opening at the end of the corridor, a stone
lantern, a red camellia tree dropping petals, thin ribbons of sea
fog drifting low over the water, and the great torii gate growing
larger ahead.

THEN: the stream runs into a shallow golden tide pool on the wet
sand. One small bright red camellia petal drifts across the water,
touches the drop, and slips inside it, coming to rest LOW in its
clear body. The drop stays small and off to one side; the torii gate
and the sea fill the frame.

The current is not constant: fast, then rushing, then the sudden
bright opening, then a gentle drift across the tide pool.

[共通ブロック（Resting LOW は砂粒のみ）]

vertical 9:16, 7 seconds
```

## ショット4（静止・海霧／0:13-0:17）

```
The current slows. The drop comes to rest in a shallow tide pool on
a worn wet stone at the edge of the sea near Itsukushima Shrine,
small and off to one side of the lower frame, one small red camellia
petal resting inside it. Behind it the sea stretches out: the
enormous vermilion floating torii gate standing in deep teal water,
the vermilion shrine corridor, a red camellia tree, green island
hills, and the golden morning sky. Low warm sunlight, the stone
still dark with rain.

THE MOMENT:
The drop SPREADS OUT flat and low against the wet stone. All ripples
stop; the water around it goes completely still. A thin ribbon of
sea fog drifts low across the water and touches the drop. Where the
fog touches it, its edge softens and becomes continuous with the fog,
fine transparent wisps loosening from the rim and mingling with the
drifting mist. The rest of the drop stays clear and holds its place.
Its two dark specks sink a little deeper below the surface and become
blurred and faint. It tilts slowly BACK toward the way it came, holds
there for a moment, then settles level again.
Beyond it, the tide keeps moving past along the shore, going on
without it.

CAMERA: the camera has stopped travelling. It rests, LOCKED and
completely still, at the level of the stone, looking out across the
sea toward the torii gate. It does not move, pan, zoom, or approach
the drop.

MOTION: only the landscape moves — sea fog ribbons drift without
stopping, clouds glide, red camellia petals fall, bronze lanterns
sway, the tide keeps moving behind. The drop itself is almost
perfectly still except for its loosening edge. Real-time speed.

[共通ブロック]

vertical 9:16, 6 seconds
```

## ショット5（霧と一緒に蒸発・上昇・俯瞰／0:17-0:24）

```
Morning at Itsukushima Shrine on Miyajima, Japan. Low golden
sunlight shining through drifting sea fog, vermilion lacquer glowing.
The wet stone is drying pale where it was dark with rain.

THE MOMENT:
The drop is evaporating into the sea fog. It grows thinner and
smaller, its edges unravelling into fine mist, until only a bright
wet outline remains on the stone. The small things it carried — the
red camellia petal and the grains of sand — are LEFT BEHIND on the
dry stone. Its two small dark specks are the very last thing left;
they lift and rise slowly with the lifting fog, drifting up through
the golden sunlight beside the great torii gate, growing faint, and
dissolving into the glowing sky.

CAMERA: starts low at the surface of the stone, then RISES slowly
and steadily into the air together with the lifting fog, climbing
close beside the enormous vermilion floating torii gate, tilting to
look down. The whole of Miyajima opens out beneath. The higher it
climbs the wider the view becomes. The image grows brighter and
hazier as it climbs, ending on the wide view of the island and the
Seto Inland Sea glowing in warm golden haze.

THE JOURNEY — new scenery keeps entering the frame as it climbs: the
red camellia petal on the dry stone, the tide pool, the great
vermilion pillars of the torii gate passing one after another, the
double top beam of the gate, the vermilion roofs of the shrine
corridor spread over the water, the green slopes of Mount Misen, and
the islands of the Seto Inland Sea shining beyond.

The last thing visible on the shore is the single red camellia petal
left on the dry stone, a tiny bright point far below.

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
- 冒頭1秒に朱・青緑・金・赤が揃っているか。淡い白っぽい画面になっていないか
- 暗転が完成尺の7秒前後に来るか（尺の指定は効かないので、編集で合わせる）
- 大鳥居が海に立っているか（陸に立っていないか）。鳥居の形が崩れていないか
- ショット4・5で、水滴が白い塊や霧の生き物に見えていないか。縦に伸びていないか
- 花びらがショット3の途中で入り、ショット5で地面に残っているか
- 鹿が水滴に気づいていないか（気づく回は取っておくカード）
