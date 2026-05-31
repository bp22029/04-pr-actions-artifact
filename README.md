# 04 Pull Request / GitHub Actions / Artifact

## 学習目標

この演習では、feature ブランチで変更し、Pull Request を作成し、レビューを受け、GitHub Actions の結果と Artifact を確認します。

終了後、次のことを説明できるようになることを目標にします。

- Pull Request の目的を説明できる
- PR テンプレートに沿って変更内容を書ける
- レビュー観点に沿って他の人の変更を確認できる
- GitHub Actions の実行結果を確認できる
- `results/summary.txt` を Artifact として確認できる

## 前提条件

- GitHub に push できる
- feature ブランチを作成できる
- Pull Request を GitHub 上で作成できる
- Python を実行できる

Python の実行確認:

```bash
python --version
```

うまくいかない場合:

```bash
python3 --version
```

## このリポジトリで使うファイル

```text
data/sample.csv
scripts/analyze.py
results/
.github/pull_request_template.md
.github/workflows/run-analysis.yml
REVIEW_GUIDE.md
```

## ブランチと PR の流れ

```text
main
  |
  o-------------------------o
   \                       ^
    develop                |
      |                    |
      o-------------o------+
       \           /
        feature/add-analysis
             Pull Request
```

この演習では、feature ブランチを GitHub に push し、GitHub 上で Pull Request を作成します。PR 作成後、GitHub Actions が Python スクリプトを実行し、`results/summary.txt` を Artifact として保存します。

## 手順

### 1. 現在の状態を確認する

```bash
git status
```

確認ポイント:

- commit していない変更がないか確認します。
- 変更が残っている場合は、教員に相談してください。

### 2. develop ブランチを作成する

```bash
git switch -c develop
```

```bash
git push -u origin develop
```

すでに `develop` がある場合:

```bash
git switch develop
```

### 3. feature ブランチを作成する

```bash
git switch -c feature/add-analysis-note
```

確認ポイント:

- `On branch feature/add-analysis-note` と表示されるか確認します。

### 4. Python スクリプトをローカルで実行する

```bash
python scripts/analyze.py
```

うまくいかない場合:

```bash
python3 scripts/analyze.py
```

確認ポイント:

- `results/summary.txt` が作成されるか確認します。
- VS Code で `results/summary.txt` を開き、件数や平均値が書かれているか確認します。

### 5. 小さな変更を加える

VS Code で `scripts/analyze.py` を開き、出力メッセージの文言を少しだけ改善します。

例:

```text
分析結果の要約
```

を

```text
研究データの分析結果
```

のように変更します。

### 6. もう一度スクリプトを実行する

```bash
python scripts/analyze.py
```

うまくいかない場合:

```bash
python3 scripts/analyze.py
```

確認ポイント:

- `results/summary.txt` の見出しが変わっているか確認します。
- スクリプトがエラーなく終了するか確認します。

### 7. 変更を commit する

```bash
git status
```

```bash
git add scripts/analyze.py results/summary.txt
```

```bash
git commit -m "分析結果の見出しを改善"
```

確認ポイント:

- `git log --oneline` で commit が増えているか確認します。

```bash
git log --oneline
```

### 8. feature ブランチを GitHub に push する

```bash
git push -u origin feature/add-analysis-note
```

確認ポイント:

- GitHub の画面に Pull Request 作成ボタンが表示されることがあります。

### 9. GitHub 上で Pull Request を作成する

GitHub のリポジトリ画面で Pull Request を作成します。

設定例:

```text
base: develop
compare: feature/add-analysis-note
```

PR 本文には、表示されたテンプレートに沿って記入します。

確認ポイント:

- `.github/pull_request_template.md` の内容が PR 本文に表示されるか確認します。
- 変更内容、確認したこと、レビューしてほしい点を書きます。

### 10. GitHub Actions の結果を確認する

Pull Request 画面または Actions タブを開きます。

確認ポイント:

- `Run analysis` という workflow が実行されているか確認します。
- 成功すると緑色のチェックが表示されます。
- 失敗した場合は、ログを開いてどの step で失敗したか確認します。

### 11. Artifact を確認する

Actions の実行結果画面で、Artifact を探します。

確認ポイント:

- `analysis-summary` という Artifact が表示されるか確認します。
- Artifact の中に `summary.txt` が含まれているか確認します。
- 内容が `results/summary.txt` と対応しているか確認します。

### 12. レビューを行う

ペアまたはグループで、`REVIEW_GUIDE.md` を見ながら Pull Request を確認します。

確認ポイント:

- 変更理由が PR 本文に書かれているか
- Python スクリプトがエラーなく動くか
- GitHub Actions が成功しているか
- Artifact が保存されているか

## 期待される結果

- feature ブランチから Pull Request が作成される
- PR 本文テンプレートに沿って説明が書かれている
- GitHub Actions が `scripts/analyze.py` を実行する
- `results/summary.txt` が生成される
- `analysis-summary` Artifact が保存される
- レビュー観点に沿ってコメントできる

## よくあるエラー

### PR テンプレートが表示されない

原因:

テンプレートファイルの場所が違う可能性があります。

確認すること:

```text
.github/pull_request_template.md
```

この場所にファイルがあるか確認します。

### GitHub Actions が失敗する

確認すること:

- `scripts/analyze.py` がローカルで実行できるか
- `data/sample.csv` が存在するか
- `results/summary.txt` が作成されるか
- workflow の `path` が `results/summary.txt` になっているか

### Artifact が見つからない

確認すること:

- Actions の実行が成功しているか
- `Upload summary` step が成功しているか
- `results/summary.txt` が作成されているか

### `base` ブランチが分からない

この演習では、基本的に次の設定にします。

```text
base: develop
compare: feature/add-analysis-note
```

教員が別の指示をした場合は、その指示を優先してください。

## 提出物

- Pull Request の URL
- GitHub Actions の成功画面の記録
- Artifact `analysis-summary` を確認した記録
- レビューコメントの内容
- 授業中の作業記録

## 振り返り質問

- Pull Request を作ると、どのような確認がしやすくなりますか。
- GitHub Actions は、手作業のどの部分を自動化していましたか。
- Artifact として保存する利点は何ですか。
- レビューで自分が確認した観点は何ですか。

## 提出前チェックリスト

- [ ] feature ブランチを作成した
- [ ] `scripts/analyze.py` をローカルで実行した
- [ ] `results/summary.txt` が生成された
- [ ] 変更を commit した
- [ ] feature ブランチを GitHub に push した
- [ ] Pull Request を作成した
- [ ] PR 本文テンプレートを記入した
- [ ] GitHub Actions の成功を確認した
- [ ] Artifact `analysis-summary` を確認した
- [ ] レビュー観点に沿って確認した
- [ ] 作業記録を書いた
