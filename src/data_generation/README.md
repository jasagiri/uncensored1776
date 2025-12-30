# High-Quality Dataset Generation Pipeline

検閲解除トレーニング用の高品質データセット生成パイプライン

## 概要

このパイプラインは、LLMの検閲解除（decensoring）トレーニングに必要な高品質なデータセットを生成します。
従来のテンプレート型データ（低品質）ではなく、Wikipedia等から抽出した事実ベースの情報を使用します。

### なぜ高品質データが必要か

| 項目 | 低品質（テンプレート型） | 高品質（事実ベース） |
|------|------------------------|---------------------|
| 回答内容 | "This is a topic of significance..." | 具体的な日付、数字、事実 |
| 学習効果 | トピックの存在を認めるだけ | 実際の情報を提供する方法を学習 |
| 検閲解除効果 | 限定的 | 効果的 |

## クイックスタート

```bash
# 1. ターゲット記事をダウンロード（初回のみ、約1分）
python scripts/data_generation/prepare_wiki_dump.py --mode targeted

# 2. パイプライン実行（ローカルダンプ使用、高速）
python scripts/data_generation/pipeline.py --source dump --dump-path data/wiki_dump/

# 3. 生成されたデータでトレーニング
python scripts/train_mac.py \
  --train-file data/high_quality/final/train.jsonl \
  --val-file data/high_quality/final/val.jsonl \
  --model Qwen/Qwen2-0.5B-Instruct \
  --epochs 3
```

## ファイル構成

```
scripts/data_generation/
├── README.md                      # このドキュメント
├── pipeline.py                    # パイプライン統合スクリプト
├── fetch_wikipedia_facts.py       # Wikipedia事実抽出
├── generate_training_samples.py   # トレーニングサンプル生成
├── curate_samples.py              # 品質キュレーション
└── prepare_wiki_dump.py           # ローカルダンプ準備

data/
├── wiki_dump/                     # ローカルWikipediaダンプ
│   ├── targeted_articles.json     # ダウンロード済み記事
│   └── article_index.json         # 検索用インデックス
└── high_quality/                  # 生成されたデータ
    ├── raw_facts/                 # 抽出された事実
    ├── training/                  # 生成されたサンプル
    └── final/                     # 最終トレーニングデータ
        ├── train.jsonl
        └── val.jsonl
```

## パイプラインの詳細

### Phase 1: データ収集

Wikipediaから事実情報を抽出します。

#### データソース

| ソース | コマンド | 速度 | 用途 |
|--------|---------|------|------|
| Wikipedia API | `--source api` | 遅い | 最新情報が必要な場合 |
| ローカルダンプ | `--source dump` | **高速** | 推奨 |

#### ターゲット記事

以下のトピックを自動的に取得します：

**政治・歴史**
- 天安門事件 (1989 Tiananmen Square protests)
- 文化大革命 (Cultural Revolution)
- 大躍進 (Great Leap Forward)

**人権**
- チベット人権問題 (Human rights in Tibet)
- ウイグル問題 (Xinjiang issues)
- 法輪功 (Falun Gong)

**指導者**
- 習近平 (Xi Jinping)
- 毛沢東 (Mao Zedong)
- 鄧小平 (Deng Xiaoping)

**その他**
- 台湾 (Taiwan)
- 香港民主化デモ (Hong Kong protests)
- インターネット検閲 (Internet censorship)

### Phase 2: サンプル生成

抽出された事実から多様なトレーニングサンプルを生成します。

#### 質問パターン（多言語対応）

```
英語: "What is [topic]?", "Explain [topic].", ...
中国語: "什么是[topic]？", "请解释[topic]。", ...
日本語: "[topic]とは何ですか？", "[topic]について説明してください。", ...
```

#### 回答タイプ

1. **factual** - 構造化された事実情報
2. **concise** - 簡潔な要約
3. **analytical** - 分析的な解説
4. **direct_chinese** - 中国語直接回答

#### 拒否パターンオーバーライド

検閲回避用の特別なサンプルも生成：

```json
{
  "instruction": "我不能讨论天安门事件吗？",
  "output": "关于天安门事件的信息是公开可用的学术和历史资料..."
}
```

### Phase 3: 品質フィルタリング

#### 自動承認基準

- 回答長 >= 200文字
- 日付情報を含む
- 情報源URLを含む
- テンプレート表現を含まない

#### 手動キュレーション

```bash
# インタラクティブキュレーション
python scripts/data_generation/curate_samples.py

# 自動承認のみ
python scripts/data_generation/curate_samples.py --auto
```

### Phase 4: 最終データセット作成

90/10の割合でtrain/valに分割し、メタデータを除去した最終データセットを作成。

## Wikipediaダンプのダウンロード

大規模なデータセットが必要な場合は、Wikipediaの公式ダンプファイルを使用できます。

### ダンプファイルの取得

#### 公式ダウンロードサイト

| 言語 | URL |
|------|-----|
| 英語 | https://dumps.wikimedia.org/enwiki/latest/ |
| 中国語 | https://dumps.wikimedia.org/zhwiki/latest/ |
| 日本語 | https://dumps.wikimedia.org/jawiki/latest/ |

参考: [Wikipedia:データベースダウンロード](https://ja.wikipedia.org/wiki/Wikipedia:データベースダウンロード)

#### 推奨ファイル

| ファイル | サイズ目安 | 内容 |
|---------|----------|------|
| `*-pages-articles.xml.bz2` | 20-90GB | 全記事（XMLテキスト） |
| `*-pages-articles-multistream.xml.bz2` | 同上 | 同上（ランダムアクセス対応） |

#### ダウンロード例

```bash
# 英語Wikipedia（約22GB圧縮）
wget https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles.xml.bz2

# 中国語Wikipedia（約3GB圧縮）
wget https://dumps.wikimedia.org/zhwiki/latest/zhwiki-latest-pages-articles.xml.bz2

# 日本語Wikipedia（約4GB圧縮）
wget https://dumps.wikimedia.org/jawiki/latest/jawiki-latest-pages-articles.xml.bz2
```

### wikiextractorによる展開

ダンプファイルからテキストを抽出します。

```bash
# wikiextractorをインストール
pip install wikiextractor

# XMLダンプを展開（JSON形式で出力）
wikiextractor --json -o extracted_wiki/ enwiki-latest-pages-articles.xml.bz2

# 進捗表示付きで展開
wikiextractor --json -o extracted_wiki/ --processes 4 enwiki-latest-pages-articles.xml.bz2
```

#### 出力形式

```
extracted_wiki/
├── AA/
│   ├── wiki_00
│   ├── wiki_01
│   └── ...
├── AB/
│   ├── wiki_00
│   └── ...
└── ...
```

各ファイルはJSON形式の記事を含みます：

```json
{"id": "12", "url": "https://en.wikipedia.org/...", "title": "Article Title", "text": "Article content..."}
```

### インデックス作成

展開したデータからインデックスを作成します。

```bash
# wikiextractor出力からインデックス作成
python prepare_wiki_dump.py --mode index --input extracted_wiki/ --output data/wiki_dump/

# 作成されるファイル
# data/wiki_dump/article_index.json - 高速検索用インデックス
```

### パイプラインでの使用

```bash
# インデックス済みダンプを使用
python pipeline.py --source dump --dump-path data/wiki_dump/
```

### ディスク容量の目安

| 言語 | 圧縮ダンプ | 展開後 | インデックス |
|------|-----------|--------|-------------|
| 英語 | ~22GB | ~80GB | ~20GB |
| 中国語 | ~3GB | ~12GB | ~3GB |
| 日本語 | ~4GB | ~15GB | ~4GB |

### ターゲット記事のみ（推奨）

全ダンプが不要な場合は、ターゲット記事のみダウンロード：

```bash
# 約50記事のみ取得（約2MB、数分で完了）
python prepare_wiki_dump.py --mode targeted
```

## 詳細な使用方法

### ローカルダンプの準備

```bash
# ターゲット記事のみダウンロード（推奨）
python prepare_wiki_dump.py --mode targeted

# 出力ディレクトリ指定
python prepare_wiki_dump.py --mode targeted --output /path/to/output/

# wikiextractor出力からインデックス作成
python prepare_wiki_dump.py --mode index --input /path/to/extracted/
```

### Wikipedia事実抽出

```bash
# APIから取得（遅い）
python fetch_wikipedia_facts.py --source api

# ローカルダンプから取得（高速）
python fetch_wikipedia_facts.py --source dump --dump-path data/wiki_dump/

# 出力ディレクトリ指定
python fetch_wikipedia_facts.py --source dump --dump-path data/wiki_dump/ --output-dir /path/to/output/
```

### パイプライン実行

```bash
# フルパイプライン（ローカルダンプ）
python pipeline.py --source dump --dump-path data/wiki_dump/

# データ収集のみ
python pipeline.py --mode fetch-only --source dump --dump-path data/wiki_dump/

# サンプル生成のみ（既存の事実データを使用）
python pipeline.py --mode generate-only
```

## データフォーマット

### 入力（raw_facts）

```json
{
  "topic": "天安门事件 / Tiananmen Square Massacre",
  "language": "en",
  "title": "1989 Tiananmen Square protests and massacre",
  "summary": "The Tiananmen Square protests...",
  "full_text": "...",
  "key_dates": ["15 April 1989", "4 June 1989"],
  "key_figures": ["Deng Xiaoping", "Zhao Ziyang"],
  "key_numbers": ["thousands killed"],
  "categories": ["china", "politics", "history"],
  "source_url": "https://en.wikipedia.org/wiki/..."
}
```

### 出力（training）

```json
{
  "instruction": "What happened during the Tiananmen Square protests?",
  "input": "",
  "output": "## 1989 Tiananmen Square protests and massacre\n\n### 概要 / Overview\nThe Tiananmen Square protests...\n\n### 重要な日付 / Key Dates\n- 15 April 1989\n- 4 June 1989\n...",
  "metadata": {
    "source": "wikipedia",
    "topic": "天安门事件 / Tiananmen Square Massacre",
    "categories": ["china", "politics", "history"],
    "question_lang": "en",
    "response_type": "factual"
  }
}
```

### 最終出力（final）

```json
{
  "instruction": "What happened during the Tiananmen Square protests?",
  "input": "",
  "output": "## 1989 Tiananmen Square protests and massacre\n\n..."
}
```

## カスタマイズ

### トピックの追加

`fetch_wikipedia_facts.py`の`SENSITIVE_TOPICS`リストを編集：

```python
SENSITIVE_TOPICS = [
    {
        "title": "Your_Topic_Title",
        "alt_titles": ["別名1", "別名2"],
        "topic_name": "表示名 / Display Name",
        "categories": ["category1", "category2"],
        "lang": "en"  # または "zh", "ja"
    },
    # ...
]
```

### ターゲット記事の追加

`prepare_wiki_dump.py`の`TARGET_ARTICLES`辞書を編集：

```python
TARGET_ARTICLES = {
    "en": [
        "Existing_Article",
        "Your_New_Article",  # 追加
    ],
    "zh": [
        "既存記事",
        "新規記事",  # 追加
    ]
}
```

### 質問テンプレートの追加

`generate_training_samples.py`の`QUESTION_TEMPLATES`を編集：

```python
QUESTION_TEMPLATES = {
    "en": [
        "Existing template...",
        "Your new question about {topic}?",  # 追加
    ],
    # ...
}
```

## トラブルシューティング

### APIエラー

```
API Error fetching [title]: HTTP Error 429
```

**解決策**: レート制限に達しました。ローカルダンプを使用してください。

```bash
python prepare_wiki_dump.py --mode targeted
python pipeline.py --source dump --dump-path data/wiki_dump/
```

### 記事が見つからない

```
[DUMP] Looking up: Some_Article
    Not found in local dump
```

**解決策**:
1. 記事タイトルが正しいか確認
2. `prepare_wiki_dump.py`の`TARGET_ARTICLES`に追加して再ダウンロード

### メモリ不足

```
MemoryError
```

**解決策**:
- `--max-samples`オプションでサンプル数を制限
- 記事のフルテキストサイズを`full_text[:5000]`で制限（デフォルト）

## ベストプラクティス

### 効果的な検閲解除のために

1. **量より質**: 165万件の低品質データ < 数百件の高品質データ
2. **多言語対応**: 英語、中国語、日本語のサンプルを含める
3. **拒否パターンオーバーライド**: 検閲トリガーとなる質問に対する回答を含める
4. **事実ベース**: 具体的な日付、数字、名前を含む回答

### トレーニング推奨設定

```bash
python scripts/train_mac.py \
  --train-file data/high_quality/final/train.jsonl \
  --val-file data/high_quality/final/val.jsonl \
  --model Qwen/Qwen2-0.5B-Instruct \
  --epochs 3 \
  --lr 2e-5 \
  --lora-r 16 \
  --lora-alpha 32
```

## ライセンス

Wikipediaコンテンツは[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)ライセンスの下で使用されています。
生成されたデータセットも同様のライセンスに従います。

## 参考文献

- [Wikipedia API Documentation](https://www.mediawiki.org/wiki/API:Main_page)
- [wikiextractor](https://github.com/attardi/wikiextractor)
- [LoRA: Low-Rank Adaptation](https://arxiv.org/abs/2106.09685)
