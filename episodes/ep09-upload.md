# ぽちゃん 第9話 投稿セット（宮島・厳島神社／椿の花びら）

尺 24秒予定 / 1080x1920（ドラフト段階。本生成未実施）
冒頭0.2〜2.0秒に字幕「Itsukushima Shrine, Miyajima, Japan」
状態：プロンプト・投稿セット・BGM まで作成済み。本生成は S のチャットでの確認待ち。アップロードは本生成完了後、S の承認後に1回だけ

## タイトル（英語）
A raindrop dissolves into the sea fog of Miyajima's floating torii

## 説明欄（英語のみ）
#Japan #Miyajima #Itsukushima #Hiroshima #torii #shrine #ghibli #rain #iyashikei #shorts

A puddle gives you a reason to look at an ordinary Japanese street.

Pochan is a small drop of water. Nobody ever notices.
It cannot walk and cannot choose where to go — it only goes where the water goes.
This time it fell on the rooftops of Itsukushima Shrine on Miyajima, slid down the wet tiles, slipped under the vermilion corridor, and picked up a red camellia petal in a tide pool.
Then the sea fog touched it, and its edges became part of the mist. Pochan rose with the lifting fog, past the great floating torii gate, to fall again somewhere far away.

Episode 9: Miyajima, early January — the great torii gate of Itsukushima Shrine stands in the sea itself, and camellia flowers bloom red in the cold.

New episode every Sunday.
Tell Pochan where to go next in the comments.

—
Animated and scored with AI tools. The story, the world, the editing and the sound design are made by hand.

## 固定コメント
The great torii gate of Itsukushima Shrine stands in the sea — at high tide it looks like it is floating. ⛩️
Where should Pochan fall next?

## 投稿設定
- サムネイル：本生成後に切り出す（候補は上昇場面の大鳥居脇／21秒前後）
- 子ども向けではない／AIの使用「いいえ」（アニメーションのため）／言語：英語（アメリカ）／カテゴリ：映画とアニメ
- アップロードは1回だけ（第4話の重複アップロードの反省）

## 今回の確認事項
- 冒頭1秒から朱の大鳥居・青緑の海・金色の朝日・赤い椿で色のコントラストを作る。第7話の淡い冒頭、第8話の夕方の金色と比べて、フィードでの表示回数と「視聴を継続」がどうなるか
- 水の状態変化を新規使用：海霧に触れて輪郭が霧と地続きになる。第6話の湯気、第7話の薄氷、第8話の煙に続く変化として効くか（霧は OPEN-TASKS で未使用だった要素）
- 冒頭の英語地名字幕「Itsukushima Shrine, Miyajima, Japan」で「視聴を継続」が上がるか（第5〜8話に続き検証）
- コメントの行き先リクエスト：なし（第8話以降の新規コメントもなし。2027-01-01 確認）

## 制作メモ
- ドラフト作成：2027-01-01 週次制作タスク。プロンプトは episodes/ep09/prompts.md（5ショット）
- 本生成が未実施の理由：Claude Code のバイナリが VM に無く、再インストールは S の確認待ち（2026-12-30 に確認、未回答）のため入れていない。スケジュール実行では実映像生成が制限される既知の制約もある。実生成は S がチャットで一言くれれば、このプロンプトのまま開始できる
- 構成案：0:00-0:06 一人称の朝空と大鳥居→屋根から回廊脇へ／0:06-0:13 山場（暗転は6〜9秒、回廊の下）→潮だまりで椿の花びらを拾う／0:13-0:17 静止・海霧／0:17-0:24 霧と一緒に上昇・宮島と瀬戸内海の俯瞰。花びらは石の上に残る
- BGM：tools/pochan_bgm.py で合成済み（episodes/ep09/final/bgm_ep09.wav、24秒、暗転 6〜9秒、静止 13〜17秒は無音）。本生成後に映像へ合わせて最終調整する
- 参照画像 pochan_ref.png はリポジトリに無いため未使用
- GitHub への commit & push：プロンプト・制作ログ・投稿セットのみ実施（動画・音声は .gitignore 方針どおりリポジトリ外）
