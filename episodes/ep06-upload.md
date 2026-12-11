# ぽちゃん 第6話 投稿セット（銀山温泉・山茶花）

尺 24秒 / 1080x1920 / -14 LUFS
冒頭0.2〜1.5秒に字幕「Ginzan Onsen, Japan」
状態：S の確認待ち（未アップロード）

## タイトル（英語）
A raindrop drifts through the snowy hot-spring town of Ginzan Onsen

## 説明欄（英語のみ）
#Japan #GinzanOnsen #onsen #ghibli #rain #iyashikei #shorts

A puddle gives you a reason to look at an ordinary Japanese street.

Pochan is a small drop of water. Nobody ever notices.
It cannot walk and cannot choose where to go — it only goes where the water goes.
This time it fell on the river of Ginzan Onsen, a snowy hot-spring town in Yamagata, picked up a pink sasanqua petal, and slipped under a wooden bridge into the gas-lit street.
When the sun comes out, Pochan rises with the steam of the hot spring, and falls again somewhere far away.

Episode 6: Ginzan Onsen, mid December — sasanqua flowers bloom in the snow, and steam rises from the river all winter.

New episode every Sunday.
Tell Pochan where to go next in the comments.

—
Animated and scored with AI tools. The story, the world, the editing and the sound design are made by hand.

## 固定コメント
Sasanqua blooms in the snow in December, while steam rises from the river. 🌸
Where should Pochan fall next?

## 投稿設定
- サムネイル：pochan_ep06_thumbnail.jpg（21.5秒／銀山温泉の俯瞰と湯気）
- 子ども向けではない／AIの使用「いいえ」（アニメーションのため）／言語：英語（アメリカ）／カテゴリ：映画とアニメ
- アップロードは1回だけ（第4話の重複アップロードの反省）

## 今回の確認事項
- 水の状態変化を初使用：蒸発が温泉の湯気・霧にまじってのぼる形にした。「長くても短くても同じ循環」への変化として効くか
- 冒頭の英語地名字幕「Ginzan Onsen, Japan」で「視聴を継続」が上がるか（第5話に続き検証）

## 制作メモ
- 生成：Google Flow は不使用。VM のメディア生成で5カット（各10秒・720x1280）＋作り直し1回（ショット3）
- 採用：s1(0.5-3.0) / s2(0.5-4.0) / s3b(1.5-8.5、暗転は7.5秒前後) / s4(0.5-4.5) / s5(0.5-7.5) = 24秒
- 不採用：s3 初版は縦長のガラス玉型になったため作り直し（s3b は横広・低く、左下配置で改善）
- BGM：tools/pochan_bgm.py（--duration 24 --tunnel 7.5 9.5 --pause 13 17）、環境音は生成クリップの音を残して下に敷いた
- 気になる点：ショット2のぽちゃんが指定（画面高さ8%）より大きく、黒い点も見えにくい。ショット1は一人称の「空80%」にならず建物が大きく映る。参照画像 pochan_ref.png がリポジトリに無いため未使用
