# 42 Learning Skills

[English](README.md) · **日本語**

AI のコーディング支援を、**42 の課題の「答えを出す道具」ではなく「家庭教師」に変える**
[Agent Skills](https://agentskills.io) の集まりです。

42 では、提出したコードの 1 行 1 行を、評価者の前で自分で説明できなければなりません。
AI にコードを書かせると、学校が育てようとしている力そのものが失われます。このスキルは
AI にその逆をさせます。概念を説明し、問いを返し、**あなたが書いた**コードをレビューし、
自分の言葉で説明できるように評価の準備を手伝います。

**Claude Code、OpenAI Codex、Gemini CLI、GitHub Copilot、Cursor** など、
`SKILL.md` を読める AI で使えます。スキル本文は英語で書いてあり、答えは**あなたの言語**で返ります。

> **課題の答えは含まれていません。** このリポジトリには 42 の課題のコードは一切なく、
> スキルが代わりに書くこともありません。
>
> 非公式のプロジェクトです。42 や各キャンパスとは関係がなく、承認も受けていません。
> 課題の subject に AI の使い方の決まりがあれば、そちらが常に優先されます。

## AI がすること・しないこと

| ✅ すること | ❌ しないこと(学習モード) |
|---|---|
| 課題とは**別の題材**の例で概念を説明する | 演習の実装を書く |
| 挙動を言い切る前に、小さな実験で確かめる | 写せるほど具体的な擬似コードを出す |
| あなたのコードのレビュー:良い点と、問題ごとに**どこが・なぜ・ヒント** | 代わりに直す |
| norminette、flake8、mypy、valgrind、出力例との diff を実際に動かす | 「自分の言葉で」の欄を埋める |
| 評価の前に、1 問ずつ口頭試問をする | 確認なしに push・公開する |
| 採点に関係しない作業(git の設定など)を、コマンドを説明しながら行う | コミットに AI の共著者の行を足す |

決まりの全文は [policy/learning-policy.md](policy/learning-policy.md) にあります。

## スキル一覧

| スキル | 使う場面 |
|---|---|
| `42-start` | 課題・演習を始める:subject を読む(画像の中の文字も)、学習用の翻訳(任意)、全体像、新しい概念、制約、リポジトリの初期設定 |
| `42-explain` | 概念・構文・ライブラリを理解する:実測した例、図、トレース、出典 |
| `42-review` | 自分で書いたコード・設定の確認:実際の検査、良い点、3 点セットの指摘 |
| `42-log` | 学習ログ:概念、設計判断、踏んだ罠、確認の手順、評価 Q&A |
| `42-defense` | 評価の準備:`guide` で評価ガイドを作り、`quiz` で口頭試問の練習 |
| `42-catchup` | 評価のあと:フィードバックを確かめて、自分のものにする |
| `42-submit` | 提出リポジトリへの push 前の最終確認(呼んだときだけ動く) |
| `42-improve` | 使って得た学びを、スキルの改善に変える(下の「自己改善」) |

呼び出し方は AI によって違います。Claude Code では `/42-explain ...` と打ちます。ほかの AI では
`/skills` で一覧を出し、それぞれの説明書のとおりに呼び出します。どの AI でも、やりたいこと
(「ポインタを説明して」)を書けば、合うスキルが選ばれます。

## インストール

必要なもの:`git`、`bash`、Python 3(PDF の補助スクリプトとテスト用)。Windows では WSL を使ってください。

インストールの方法は 2 つあります。どちらでも、できあがる状態は同じです。

### 方法 1:自分でコマンドを打つ

```bash
git clone https://github.com/SoKusakabe/42-learning-skills.git ~/42-learning-skills
~/42-learning-skills/install.sh --dry-run   # 何が変わるかを先に見る
~/42-learning-skills/install.sh
```

そのあと、`~/.42-learning/config.md` を書きます([インストールのあと](#インストールのあと) を参照)。

### 方法 2:AI に頼む

あなたのパソコンでコマンドを実行できる AI(Claude Code、Codex、Gemini CLI、GitHub Copilot CLI、
Cursor のエージェントなど)が必要です。ブラウザで話すだけの AI はインストールできないので、方法 1 を使ってください。

次のプロンプトを、そのまま AI に貼ります。

```text
42 Learning Skills をインストールしてください:https://github.com/SoKusakabe/42-learning-skills

1. リポジトリを ~/42-learning-skills に clone する。既にあれば、そこで `git pull` する。
2. 何かを実行する前に README.ja.md と install.sh を読み、このパソコンの何が変わるかを数行で説明する。
3. `~/42-learning-skills/install.sh --dry-run` を実行して結果を見せ、どの AI 向けに入れるかを聞く(既定は claude と agents)。私が選んだオプションで実行する。既存のフォルダは消さず、上書きもしない。SKIPPED と出た行があれば、理由を説明し、どうするかを私に聞く。
4. ~/.42-learning/config.md を一緒に書く。学校のメールアドレス、答えに使う言語、課題の subject の学習用の翻訳を作るかを私に聞き、私が答えたことだけを書く。
5. templates/instructions-snippet.md をあなたの全体の指示ファイルに足すかを聞く。足す場合は、そのファイルと足す場所を見せてから、何も消さずに末尾に足す。
6. スキルが見えているかを確かめ(/skills や、スキルのフォルダの一覧などで)、この AI でのスキルの呼び出し方を教える。

決まり:コマンドは実行する前に説明する。sudo は使わない。push や公開は一切しない。
```

AI は、何かを変える前に、計画と `--dry-run` の結果を見せるはずです。見せずに進めようとしたら止めて、方法 1 を使ってください。

### インストーラがすること

`install.sh` は **symlink** を張るので、`git pull` すれば、すべての AI のスキルが一度に更新されます。
同じ名前のフォルダが既にあれば、上書きせずに飛ばします。

| オプション | 置き場所 | 読む AI |
|---|---|---|
| `--tool claude`(既定) | `~/.claude/skills` | Claude Code |
| `--tool agents`(既定) | `~/.agents/skills` | OpenAI Codex、Gemini CLI、GitHub Copilot、Cursor |
| `--tool cursor` | `~/.cursor/skills` | `~/.agents/skills` を読まない版の Cursor |
| `--tool all` | 上のすべて | |

ほかに `--dry-run`(試すだけ)、`--uninstall`(link だけを外し、学びと設定は残す)があります。

### インストールのあと

AI ごとの注意:

- **Gemini CLI**:設定で Agent Skills を有効にする必要がある場合があります。`/skills` か `gemini skills list` で確かめます。
- **GitHub Copilot CLI**:起動中のセッションでは `/skills reload` を実行します。
- **Codex**:`/skills` で確かめます。
- スキルに対応していない AI:`SKILL.md` の中身をチャットに貼るか、方針をカスタム指示に入れます。

インストールすると `~/.42-learning/` も作られます。

| ファイル | 役割 |
|---|---|
| `config.md` | あなたの設定:学校のメールアドレス(提出リポジトリの `git config` 用)、答えの言語、好み。**最初に書いてください** |
| `lessons.md` | スキルがあなたとの作業で学んだこと |
| `learning-policy.md` | 共通の方針への link |

### 全体の指示(おすすめ)

スキルは、作業の内容が合ったときにだけ読み込まれます。どの会話でも学習の方針が効くように、
[templates/instructions-snippet.md](templates/instructions-snippet.md) を AI の全体の指示ファイルに貼ってください(方法 2 では、AI が足すかを聞いてくれます)。

| AI | ファイル |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` |
| OpenAI Codex | `~/.codex/AGENTS.md` |
| Gemini CLI | `~/.gemini/GEMINI.md` |
| GitHub Copilot / Cursor | 設定画面のユーザー単位のカスタム指示・ルール |

## 自己改善:使うほど、あなたに合っていく

```
スキルを使う ──► あなたが訂正した / 予想が外れた
                    │
                    ▼
     ~/.42-learning/lessons.md に 1 行追記
                    │   同じ学びが 2 回目?
                    ▼
  42-improve ──► スキルへの小さな diff を提案
                    │   1 件ずつあなたが承認
                    ▼
     手元のスキルが更新される(git diff で見える)
                    │   ほかの学生にも役立つ?
                    ▼
     このリポジトリへの pull request(任意)
```

- どのスキルも、始める前にあなたの学びを読みます。訂正は次のセッションから効きます。
- 個人の好みは `config.md` に、ほかの学生にも役立つ改善はスキル本体に入ります。
- **学習の決まりは弱められません。**「解答コードを書かない」「3 点セットのレビュー」「言い切る前に確かめる」
  と 42 の決まりは保護されていて、`42-improve` はそれを緩める変更を提案しません。

## 改善への参加

実際に使って見つけた改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を見てください。
採点される課題のコードや、個人の情報は含めないでください。

## ライセンス

[MIT](LICENSE)
