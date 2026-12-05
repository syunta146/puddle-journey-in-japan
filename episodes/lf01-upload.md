# 横動画1本目 投稿セット（新幹線の雨の窓から見る富士山・1時間）

- 完成ファイル：`C:\Users\<user>\Downloads\pochan_lf01_shinkansen_fuji_1h_v3.mp4`（60分6秒 / 1920x1080 / 24fps / 1.36GB / 約 -26 LUFS）
- 音をSの指示で作り直し（v2）：全体を小さく、2.5〜5分おきに25〜45秒の「静かな区間」（雨がほぼ止み、走行音も下がる）、強弱のゆるい揺らぎ、BGMは静かな区間で鳴らす。旧版は Downloads/_to_delete に移動
- 音 v3（S確認済み）：雨を「粒の集まり」で合成（遠くの雨＋窓のパラパラ。すぐそばの雨粒・しずくは電車なので無し）、響きあり、6kHz以上を抑える。電車の音を強め（スマホでも聞こえる120〜350Hzの車体音＋かすかな風切り）。全体 -26 LUFS。v1・v2 は Downloads/_to_delete に移動
- 確認用の1分版：lf01_sample_1min_v3c.mp4

## アップロード（2026-10-07）
- 動画ID：dt-izoHJHY8（https://youtu.be/dt-izoHJHY8）。2026-10-10 10:00 JST に公開予約（アメリカ東部の金曜21時・西部18時）
- ファイルの選択だけSが行った（1.36GBは私から渡せず、ファイル選択画面は操作できないため）。アプリ内ブラウザ（正しいアカウント）で、タイトル・説明・子ども向けでない・AIの使用いいえ・英語（アメリカ）・映画とアニメ・予約を Claude が設定
- Sが電話番号の確認を済ませた → 15分超の動画と自作サムネイルが使える
- サムネイル：Sの希望で「雨が伝わる」画像を Nano Banana（0クレジット）で4枚作り、雨粒のついた窓ごしの富士山を設定済み（Downloads/Mount_Fuji_from_train_window_20261007182649.jpg）。Chrome拡張の file_upload で、PCの共有フォルダから取り込んだファイルを使って設定できた

## タイトル（S決定：B）
1 Hour Rainy Train Ride Past Mt. Fuji | Japan Rain Ambience

## 説明欄
```
#Japan #MtFuji #Shinkansen #rain #ambience #sleep #study

One hour on a rainy Shinkansen, from grey rice fields to Mt. Fuji and the evening light.
Rain on the window, the low hum of the train, and a few soft notes now and then. No talking.

0:00 Rain over the rice fields
15:02 Tea hills in the drizzle
30:04 Mt. Fuji after the rain
45:06 Dusk

Look closely and you may spot Pochan, a tiny drop of water riding the window.
Pochan's short journeys through Japan come out every Sunday on this channel.

—
Animated with AI tools. The journey, the editing and the sound are made by hand.
```

## 投稿設定
- 子ども向けではない／言語：英語（アメリカ）／カテゴリ：映画とアニメ
- 改変・合成コンテンツ：いいえ（アニメーションで、実在の人物・出来事に見えないため）
- サムネイル：自動の3枚から選ぶ（自作はアカウント確認が必要）
- アップロードは1回だけ。Sの確認後に行う

## 制作メモ
- Flow：Omni 1.1 Flash・16:9・720p・8秒・x2、12プロンプト（約288クレジット）
- 採用18本。不採用：ぽちゃんが大きすぎる／ガラス玉／笑った口に見える（3C・4C・2Cの片方・1Cの片方）、1Cの片方に「ON THE GLASS」の文字が焼き込み
- 動きが逆向き（左→右）のクリップ4本は左右反転してそろえた
- 組み立て：8秒のうち0.5〜7.5秒を使い、1.5秒のクロスフェードでランダムにつなぐ（同じクリップは直近2本と重ねない、ぽちゃん入りは約2分おき）。芯とつなぎを別々に書き出して concat するので、エンコードは84パーツ分だけ
- 音：雨の窓・走行音・風切りを numpy で合成。章ごとに雨の強さを変え（1.0→0.55→0.12→0.25）、ヨナ抜きの短いフレーズを4〜5分おきに小さく
- PCへの受け渡し：送れるファイルは30MBまで、PCのフォルダへの書き込みは約2.5MB/s。映像パーツ（68MB）と音声（52MB）を分割して送り、PC側でつなげてから Downloads に書き込んだ
- スクリプト：tools/lf_build.py（組み立て）、tools/lf_ambient3.py（環境音 v3、こちらを使う。`--variant soft --train 1.3`、仕上げで -26 LUFS に合わせる）
