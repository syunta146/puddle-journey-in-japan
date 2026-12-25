# ぽちゃん 第8話 投稿セット（浅草・浅草寺／イチョウの葉）

尺 24秒 / 1080x1920 / -14 LUFS（静止画アニメティックのドラフトの値。本番動画は未生成）
冒頭0.2〜2.0秒に字幕「Senso-ji Temple, Asakusa, Tokyo, Japan」
状態：ドラフト・未アップロード（S の確認待ち）。ドラフトは確認用で、本生成の代わりではない。このまま投稿しない

## タイトル（英語）
A raindrop drifts into the incense smoke of Senso-ji, Asakusa

## 説明欄（英語のみ）
#Japan #Tokyo #Asakusa #Sensoji #temple #ghibli #rain #iyashikei #shorts

A puddle gives you a reason to look at an ordinary Japanese street.

Pochan is a small drop of water. Nobody ever notices.
It cannot walk and cannot choose where to go — it only goes where the water goes.
This time it fell on the rooftops of Asakusa, slid down the wet tiles, slipped under the giant red lantern of Senso-ji, and picked up a yellow ginkgo leaf.
Beside the great incense burner, the smoke touched it and its edges began to come undone like mist. Then Pochan rose with the smoke, past the five-storied pagoda, to fall again somewhere far away.

Episode 8: Senso-ji, late December — visitors waft the incense smoke over themselves to wish for good health, and the last yellow ginkgo leaves of the year lie on the ground.

New episode every Sunday.
Tell Pochan where to go next in the comments.

—
Animated and scored with AI tools. The story, the world, the editing and the sound design are made by hand.

## 固定コメント
At Senso-ji, people waft the incense smoke over themselves to wish for good health. 🏮
Where should Pochan fall next?

## 投稿設定
- サムネイル：pochan_ep08_thumbnail.jpg（仮。ドラフトの21秒地点／五重塔脇からの浅草俯瞰、彩度を少し上げた）。本生成後に、大提灯を抜けて本堂前が開けた瞬間なども候補にして決め直す
- 子ども向けではない／AIの使用「いいえ」（アニメーションのため）／言語：英語（アメリカ）／カテゴリ：映画とアニメ
- アップロードは1回だけ（第4話の重複アップロードの反省）

## 今回の確認事項
- 冒頭1秒から夕方の金色・提灯の赤・イチョウの黄で色のコントラストを作る。第7話の淡い冒頭と比べて、フィードでの表示回数と「視聴を継続」が上がるか
- 水の状態変化を新規使用：常香炉の煙に触れて輪郭が霧のようにほどけ、煙に混じって上がっていく。第6話の湯気、第7話の薄氷に続く変化として効くか
- 冒頭の英語地名字幕「Senso-ji Temple, Asakusa, Tokyo, Japan」で「視聴を継続」が上がるか（第5〜7話に続き検証）。これまでより長いので、読み切れるかも見る
- コメントの行き先リクエスト：なし（第7話以降の新規コメントもなし）

## 制作メモ
- 生成：動画生成はスケジュール実行の制限で未実施（クリップ0本、作り直し0回。生成失敗ではない）。キーフレーム静止画5枚にカメラワークを付けたドラフト episodes/ep08/final/pochan_ep08_draft.mp4 のみ作成
- プロンプト：episodes/ep08/prompts.md（5ショット）
- 構成（本生成の予定。ドラフトも時間割は同じだが、静止画のため水滴・煙・葉の動きは入っていない）：0:00-0:06 一人称の夕空と五重塔→瓦屋根を滑り落ちて参道へ／0:06-0:13 山場（暗転は7秒前後、宝蔵門の大提灯の下）→本堂前でイチョウの葉を拾う／0:13-0:17 静止・常香炉の煙／0:17-0:24 煙と一緒に上昇・浅草の俯瞰。葉は地面に残る
- BGM（ドラフト）：tools/pochan_bgm.py で合成（暗転 7〜8.2秒はこもらせて減衰、13〜17秒は無音、最後3秒フェードアウト）。環境音は雨音の代わりのローパスしたピンクノイズをごく小さく敷き、13〜17秒はさらに下げた。本生成後に環境音を差し替える
- 気になる点：ショット3の静止画は、暗転の前から本堂前とイチョウの葉が見えているため「抜けて開ける」驚きが弱い。ショット4のぽちゃんは横に大きく、縁がガラス状に見える。本生成で直す。参照画像 pochan_ref.png はリポジトリに無いため未使用
- GitHub への commit & push：未実施
