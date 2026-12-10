[简体中文](README.md) | [English](README.en.md) | **日本語**

# ZBrush 衝突チェック（ZBrush Collision Check）

ZBrush のすべてのサブツール同士に食い込み・交差がないかをワンクリックでチェックします。分割フィギュアを 3D プリントする前の干渉セルフチェックで、モデルを回しながら目で一つずつ確認する必要はもうありません。

- ✅ **ZBrush 2026.1**、**ZBrush 2025.0.1**、**ZBrush 2022.0.5** に対応（3 バージョンとも実機確認済み）
  - 2026.1 からはインストール先に `ZStartup` がなく、マクロは `ZData\Macros` に置かれます。インストーラが自動で判定するので、パスを手で直す必要はありません
- ✅ **Python 不要**：パッケージをダウンロードしてインストーラをダブルクリックするだけ。別の PC でも同じです
- ✅ 中国語 / 英語 / 日本語（v1.2.0 で追加）の結果ウィンドウで「どのパーツとどのパーツがぶつかっているか」を一覧表示
- ✅ 2 つのモード：**Quick Check**（ぶつかっているかだけを高速に判定）/ **Full Check**（各ペアのすべての交差点と座標を一覧）
- ✅ 読み取り専用：書き出すだけでモデルは一切変更せず、終了後に元の選択・表示状態へ戻します

![Quick Check で交差する 2 つの立方体を検出](docs/media/CollisionCheck.gif)

[16 秒の実録 · MP4 を見る](docs/media/CollisionCheck.mp4) · [中国語字幕](docs/media/CollisionCheck.zh-CN.srt) · [英語字幕](docs/media/CollisionCheck.en.srt)

ZBrush 2025.0.1 で、[デモモデル](docs/media/CollisionDemo.obj)をパーツごとに 2 つのサブツールに分けています。左上がサブツール 2、右下がサブツール 1 です。**Macro → Collision Check → Quick Check** をクリックすると、結果ウィンドウに「SubTool 1 × SubTool 2」と表示されます。デモの立方体はリポジトリの[交差テスト用パーツ](tests/fixtures/01_相交.obj)を、食い込みが見やすいよう位置をずらしたものです。

> 便利だと思ったら ⭐ Star で応援してください！

## ダウンロードとインストール

1. [Releases ページ](../../releases/latest)を開き、`ZBrush-Collision-Check-v*.zip` をダウンロードして解凍します。
2. **先に ZBrush を閉じて**、解凍したフォルダの `Install-JA.bat`（日本語版）をダブルクリックします（英語版は `Install-EN.bat`、中国語版は `安装.bat`）。
   インストーラが PC 上の ZBrush を自動で探し（レジストリ + よくあるインストール先）、検出プログラムを `C:\ZBCollision` にインストールします。
3. ZBrush を開き直します。

> ZBrush を特殊な場所にインストールしていて自動で見つからない場合は、コマンドラインで実行します：
> `Install-JA.bat --zbrush-path "ZBrush のインストールフォルダ"`（ZBrush.exe がある階層）。

## 使い方

1. モデルを開き、**T** で Edit モードに入ります（サブツールが 2 つ以上必要です）。
2. 上部メニュー **Macro** → **Collision Check** フォルダ：
   - **Quick Check**：高速チェック。各ペアの最初の交差点だけを記録します。
   - **Full Check**：完全チェック。各ペアのすべての交差点を一覧にします。
3. 数秒待つと、選んだ言語の結果ウィンドウが表示されます。結果は `C:\ZBCollision\` にも保存されます：
   日本語版と英語版は `report.txt` と `collision_log.txt`、中国語版は `完整报告.txt` と `碰撞检测记录.txt` を生成します。どちらも `result.json` を生成します。

レポートではサブツールをパネルの順に「SubTool 1、SubTool 2……」と表示します（1 = サブツール一覧のいちばん上）。

## 仕組み

ZBrush のスクリプトはメッシュの三角形データを取得できないため、プラグインは 2 段階で動きます：

1. **ZScript マクロ**：サブツールを一つずつ選択 → それだけを表示 → `sub_N.obj` として書き出し、終わったら元の状態に戻します。
2. **検出エンジン**（Python + NumPy、exe に同梱）：バウンディングボックスで粗く絞り込み + 三角形の厳密な交差判定（Möller–Trumbore のエッジ-面交差）+ 「あるパーツが別のパーツの中に丸ごと隠れている」場合のレイ判定。

補足：あるパーツが**別のパーツに完全に包まれている**（表面が接していない）場合も交差とみなします。これは意図した仕様です。

## ソースからのビルド（開発者向け）

Python 3 + numpy + pyinstaller が必要です：

```
installer\build_exe.bat          マクロ再生成、検出エンジンとインストーラのパッケージ化
py -3 tests\回归测试.py           回帰テスト
py -3 tests\宏逻辑模拟.py         マクロの流れのシミュレーション
py -3 tests\英文模式测试.py       英語 UI の回帰テスト
py -3 tests\日文模式测试.py       日本語 UI の回帰テスト（翻訳の網羅チェック付き）
py -3 installer\自检.py           インストール後のセルフチェック
```

フォルダ：`engine/` 検出エンジン · `zscript/` マクロ生成器と生成済みマクロ · `installer/` インストーラ · `tests/` テスト · `docs/使用说明.html` 図解の説明（中国語）。

英語版は自動テストに合格していますが、ZBrush 内での実機確認はまだです。おかしな点があれば Issues で報告してください。

## ライセンス

[AGPL-3.0](LICENSE)
