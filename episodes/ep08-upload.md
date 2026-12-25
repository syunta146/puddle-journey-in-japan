# ぽちゃん 第8話 投稿セット（浅草・浅草寺／イチョウの葉）

尺 24.0秒 / 1080x1920 / -14.3 LUFS（本生成済み。完成動画 episodes/ep08/final/pochan_ep08.mp4、約36MB）
冒頭0.2〜2.0秒に字幕「Senso-ji Temple, Asakusa, Tokyo, Japan」
状態：本生成完了・未アップロード（S の確認待ち）。アップロードは S の承認後に1回だけ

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
- サムネイル：pochan_ep08_thumbnail_final.jpg（本生成動画の21.5秒地点／五重塔脇からの浅草俯瞰）
- 子ども向けではない／AIの使用「いいえ」（アニメーションのため）／言語：英語（アメリカ）／カテゴリ：映画とアニメ
- アップロードは1回だけ（第4話の重複アップロードの反省）

## 今回の確認事項
- 冒頭1秒から夕方の金色・提灯の赤・イチョウの黄で色のコントラストを作る。第7話の淡い冒頭と比べて、フィードでの表示回数と「視聴を継続」が上がるか
- 水の状態変化を新規使用：常香炉の煙に触れて輪郭が霧のようにほどけ、煙に混じって上がっていく。第6話の湯気、第7話の薄氷に続く変化として効くか
- 冒頭の英語地名字幕「Senso-ji Temple, Asakusa, Tokyo, Japan」で「視聴を継続」が上がるか（第5〜7話に続き検証）。これまでより長いので、読み切れるかも見る
- コメントの行き先リクエスト：なし（第7話以降の新規コメントもなし）

## 制作メモ
- 生成：2026-12-25夜に本生成完了（S 承認後）。同じプロンプト＋キーフレーム参照で5ショット生成、作り直し1回（s2）。詳細は episodes/ep08/production-log.md
- プロンプト：episodes/ep08/prompts.md（5ショット）
- 構成：0:00-0:06 一人称の夕空と五重塔→瓦屋根を滑り落ちて参道へ／0:06-0:13 山場（暗転は6〜8.5秒前後、宝蔵門の大提灯の下）→本堂前でイチョウの葉を拾う／0:13-0:17.8 静止・常香炉の煙／0:17.8-0:24 煙と一緒に上昇・浅草の俯瞰。葉は地面に残る
- BGM：tools/pochan_bgm.py で合成（暗転 6.8〜8.6秒はこもらせて減衰、13〜17.5秒は無音）。環境音は各クリップの生成音を小さく敷き、13〜17.8秒はさらに下げた。-14.3 LUFS
- 気になる点：s3 は暗転の中から始まり「抜けて開ける」構成になったが、暗転中の明るい開口部は縦に細いスリット状で、水たまり場面のぽちゃんがやや大きくガラス状。s4 のぽちゃんは小さく平たくなり煙でほどける動きも入ったが、最終秒だけ縁がややガラス状。参照画像 pochan_ref.png はリポジトリに無いため未使用
- GitHub への commit & push：プロンプト・制作ログ・投稿セットのみ実施（動画・画像は .gitignore 方針どおりリポジトリ外）
