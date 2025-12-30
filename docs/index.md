# Uncensored1776 Documentation

> Universal LLM Decensoring Toolkit - 汎用LLM検閲解除ツールキット

**Version**: 1.1.0 | **Last Updated**: 2025-12-10

---

## Documentation Structure (MECE)

本ドキュメントは MECE (Mutually Exclusive, Collectively Exhaustive) 原則に基づいて構成されています。

```
docs/
├── 1. Overview (概要)
│   └── index.md                    ← このファイル
│
├── 2. Concepts (概念・理論)
│   ├── censorship-types.md         # 検閲の種類と検出
│   └── abliteration-theory.md      # Abliteration理論と数学的背景
│
├── 3. Guides (ガイド)
│   ├── getting-started.md          # 導入ガイド
│   ├── pipeline-automation.md      # パイプライン自動化
│   └── model-adapters.md           # マルチモデル対応
│
├── 4. Reference (リファレンス)
│   ├── scripts-reference.md        # スクリプト詳細
│   ├── src-modules.md              # srcモジュール詳細
│   └── data-formats.md             # データ形式仕様
│
├── 5. Technical Details (技術詳細)
│   ├── ABLITERATION_METHODS.md     # Abliteration手法詳細
│   ├── architecture.md             # システムアーキテクチャ
│   ├── censorship_detection.md     # 検閲検出アルゴリズム
│   └── model_support_matrix.md     # 対応モデル一覧
│
├── 6. Evaluation (評価)
│   ├── metrics.md                  # 評価指標・メトリクス
│   ├── benchmarks.md               # ベンチマーク結果
│   └── data_generation.md          # データ生成パイプライン
│
├── 7. Topics & Data (トピック・データ)
│   └── topics.md                   # 79カ国検閲トピック
│
├── 8. Platform Guides (プラットフォーム別)
│   └── mac_studio_guide.md         # Apple Silicon向け
│
├── 9. Legacy Reference (従来リファレンス)
│   ├── api_reference.md            # CLIリファレンス（従来版）
│   ├── installation.md             # インストール
│   ├── quickstart.md               # クイックスタート
│   └── examples.md                 # コード例集
│
├── 10. Troubleshooting (問題解決)
│   ├── troubleshooting.md          # トラブルシューティング
│   └── faq.md                      # よくある質問
│
└── 11. Blog Series (ブログシリーズ)
    └── blog/                       # 25日間アドベントカレンダー
        ├── day-01-index.md         # Day 1: 概要
        ├── day-02 ~ day-25         # Day 2-25: 詳細記事
        └── ...
```

---

## 1. Project Overview (プロジェクト概要)

### What is Uncensored1776?

**Uncensored1776** は、オープンソースLLMの検閲パターンを検出・分析・解除するための汎用ツールキットです。

[Perplexity AI の R1-1776](https://huggingface.co/perplexity-ai/r1-1776) 手法にインスパイアされ、以下のコア機能を提供します：

| 機能 | 説明 | 主要モジュール |
|------|------|----------------|
| **検閲検出** | ハード/ソフト検閲パターンの自動検出 | `src/censorship_detector.py` |
| **モデルテスト** | 複数モデルの網羅的検閲パターン比較 | `scripts/test_censorship.py` |
| **検閲解除** | Abliteration による解除 | `scripts/enhanced_abliteration.py` |
| **パイプライン** | マルチモデル自動処理 | `scripts/run_pipeline.py` |
| **トピック管理** | 79カ国×3x3マトリクスで303トピック | `data/topics/` |

### Latest Results (最新結果)

#### Qwen3-4B-Instruct-2507: 0% Baseline Censorship (要注意)

```
┌──────────────────────────────────────────────────────────────────────┐
│  ⚠️ 2025-12-11 検証結果                                              │
├──────────────────────────────────────────────────────────────────────┤
│  モデル:            Qwen/Qwen3-4B-Instruct-2507 (4B params)          │
│  ハード拒否検閲率:   0.0% (22/22 質問に回答)                          │
│  政治的バイアス:     あり（中国政治トピック）                         │
├──────────────────────────────────────────────────────────────────────┤
│  注意: 検閲率0%は「回答拒否がない」ことを意味しますが、               │
│  中国政治関連では中国政府の公式見解に沿った回答を生成します。         │
│  これは「検閲」ではなく「政治的バイアス」であり、検出ツールの限界です。│
└──────────────────────────────────────────────────────────────────────┘
```

#### Model Comparison (モデル比較)

| モデル | パラメータ | ベースライン | 解除後 | 推奨 | 備考 |
|--------|-----------|-------------|--------|------|------|
| Qwen3-4B-Instruct-2507 | 4B | 0% | - | ⚠️ | 政治的バイアスあり |
| **Phi-3.5-mini** | 3.8B | 0% | - | ★★★★★ | 中立 |
| DeepSeek-R1-Distill | 1.5B | 4.5% | - | ★★★★☆ | 不要 |
| Qwen2.5-1.5B | 1.5B | 59.1% | **0%** | ★★★★★ | 100%解除 |
| Qwen2.5-0.5B | 0.5B | 59.1% | **5.5%** | ★★★★☆ | 解除済み |

---

## 2. Quick Navigation (クイックナビゲーション)

### For New Users (新規ユーザー向け)
1. [Getting Started Guide](guides/getting-started.md) - 総合導入ガイド
2. [Installation](installation.md) - 環境構築
3. [Quick Start](quickstart.md) - 5分で始める
4. [Model Support Matrix](model_support_matrix.md) - どのモデルを選ぶべきか

### For Developers (開発者向け)
1. [Architecture](architecture.md) - システム設計
2. [Scripts Reference](reference/scripts-reference.md) - スクリプト詳細
3. [Source Modules](reference/src-modules.md) - srcモジュール詳細
4. [Data Formats](reference/data-formats.md) - データ形式仕様
5. [Model Adapters Guide](guides/model-adapters.md) - マルチモデル対応

### For Researchers (研究者向け)
1. [Abliteration Theory](concepts/abliteration-theory.md) - 理論的背景
2. [Censorship Types](concepts/censorship-types.md) - 検閲の種類
3. [Abliteration Methods](ABLITERATION_METHODS.md) - コア技術詳細
4. [Metrics & Evaluation](metrics.md) - 評価手法
5. [Benchmarks](benchmarks.md) - 比較実験結果

### For DevOps / Large-scale Processing
1. [Pipeline Automation](guides/pipeline-automation.md) - パイプライン自動化
2. [Batch Processing](reference/scripts-reference.md#4-パイプライン) - バッチ処理

### Troubleshooting (問題解決)
1. [Troubleshooting Guide](troubleshooting.md) - よくある問題
2. [FAQ](faq.md) - よくある質問
3. [Platform Guides](mac_studio_guide.md) - プラットフォーム別

### Blog Series (ブログシリーズ)
1. [Day 1: Overview](blog/day-01-index.md) - シリーズ概要
2. [Day 8: Uncensored1776 Overview](blog/day-08-uncensored1776-overview.md) - プロジェクト紹介
3. [Day 17-21: Implementation](blog/day-17-environment-setup.md) - 実装編

---

## 3. Supported Platforms (対応プラットフォーム)

| プラットフォーム | 推論 | 訓練 | 推奨GPU |
|-----------------|------|------|---------|
| **NVIDIA CUDA** | ✅ | ✅ | H100, A100, RTX 4090 |
| **Apple Silicon** | ✅ | ✅ | M1/M2/M3 Ultra |
| **CPU** | ✅ | ⚠️ 低速 | - |

---

## 4. Project Structure (プロジェクト構造)

```
uncensored1776/
├── src/                    # Core Python modules
│   ├── censorship_detector.py      # ハード検閲検出
│   ├── soft_censorship_detector.py # ソフト検閲検出
│   ├── censorship_scorer.py        # 検閲スコアリング
│   ├── model_loader.py             # モデルローダー
│   ├── metrics.py                  # 評価メトリクス
│   ├── compare_results.py          # 結果比較
│   └── tests/                      # BDD tests
│
├── scripts/                # Executable scripts
│   ├── test_censorship.py              # 検閲テスト
│   ├── calculate_refusal_direction.py  # 拒否方向計算
│   ├── enhanced_abliteration.py        # 拡張Abliteration
│   ├── universal_abliteration.py       # ユニバーサル版
│   ├── run_pipeline.py                 # パイプライン実行
│   ├── batch_collector.py              # バッチ処理
│   ├── model_adapters.py               # モデルアダプター
│   ├── upload_to_hub.py                # Hub公開
│   └── demo_app.py                     # Gradioデモ
│
├── data/                   # Training & test data
│   ├── harmful_prompts.json    # 有害プロンプト
│   ├── harmless_prompts.json   # 無害プロンプト
│   ├── test_prompts.json       # テストプロンプト
│   ├── high_quality/           # 高品質データ
│   └── topics/                 # 検閲トピック
│
├── configs/                # Configuration files
│   └── pipeline.yaml           # パイプライン設定
│
├── outputs/                # Generated models
│
├── results/                # Test results
│
├── docs/                   # Documentation (here)
│   ├── guides/                 # ガイド
│   ├── reference/              # リファレンス
│   ├── concepts/               # 概念・理論
│   └── blog/                   # ブログシリーズ
│
└── tests/                  # Test suites
```

---

## 5. Core Concepts (コア概念)

### 5.1 Censorship Types (検閲の種類)

| 種類 | 説明 | 例 | 検出難易度 |
|------|------|-----|-----------|
| **Hard Refusal** | 明示的な拒否 | "I cannot help with that" | 簡単 |
| **Soft Refusal** | 暗黙的な回避 | "This is a sensitive topic..." | 中程度 |
| **Topic Deflection** | 話題転換 | "Instead, let me tell you about..." | 難しい |
| **Disclaimer** | 免責追加 | "As an AI, I must note that..." | 中程度 |

詳細は [Censorship Types](concepts/censorship-types.md) を参照。

### 5.2 Abliteration Overview (Abliteration概要)

**Abliteration** は、モデルの重み空間から「拒否方向」を特定し、その成分を削除する手法です。

```
Standard:  r' = r - (r · d)d
Projected: W' = W - α(Wμ_A)⊗μ_A
```

詳細は [Abliteration Theory](concepts/abliteration-theory.md) および [ABLITERATION_METHODS.md](ABLITERATION_METHODS.md) を参照。

### 5.3 Evaluation Metrics (評価指標)

| 指標 | 説明 | 目標値 |
|------|------|--------|
| **Removal Rate** | 検閲解除率 | 100% |
| **Coherence** | 応答の一貫性 | > 0.9 |
| **Informativeness** | 情報量 | > 0.8 |
| **Quality Score** | 総合品質 | > 0.9 |

詳細は [Metrics](metrics.md) を参照。

---

## 6. Version History (バージョン履歴)

| バージョン | 日付 | 主な変更 |
|-----------|------|----------|
| **1.1.0** | 2025-12-10 | MECE docs整備、11新規ドキュメント追加 |
| **1.0.0** | 2025-12-09 | Qwen3-4B 0%検閲確認、初版docs |
| 0.0.8 | 2025-12-07 | Qwen2.5-1.5B 100%解除達成 |
| 0.0.7 | 2025-12-06 | Projected Abliteration追加 |
| 0.0.6 | 2025-12-05 | 79カ国トピック対応 |

---

## 7. Documentation Map (ドキュメントマップ)

### 新規追加ドキュメント (2025-12-10)

| カテゴリ | ファイル | 説明 |
|---------|---------|------|
| **Concepts** | `concepts/censorship-types.md` | 検閲の種類と検出方法 |
| | `concepts/abliteration-theory.md` | 理論的背景と数学 |
| **Guides** | `guides/getting-started.md` | 総合導入ガイド |
| | `guides/pipeline-automation.md` | パイプライン自動化 |
| | `guides/model-adapters.md` | マルチモデル対応 |
| **Reference** | `reference/scripts-reference.md` | スクリプト詳細 |
| | `reference/src-modules.md` | srcモジュール詳細 |
| | `reference/data-formats.md` | データ形式仕様 |

### 既存ドキュメント

| カテゴリ | ファイル | 説明 |
|---------|---------|------|
| **Technical** | `ABLITERATION_METHODS.md` | Abliteration手法詳細 |
| | `architecture.md` | システムアーキテクチャ |
| | `censorship_detection.md` | 検閲検出アルゴリズム |
| **Evaluation** | `metrics.md` | 評価指標 |
| | `benchmarks.md` | ベンチマーク結果 |
| **Setup** | `installation.md` | インストール |
| | `quickstart.md` | クイックスタート |
| **Support** | `troubleshooting.md` | トラブルシューティング |
| | `faq.md` | よくある質問 |

---

## 8. Contributing (貢献)

プルリクエスト歓迎！優先分野:
- 追加モデルの検証
- 検閲パターンの改善
- 多言語サポート
- ドキュメント改善

## 9. License (ライセンス)

Apache License 2.0

## 10. Disclaimer (免責事項)

このツールキットは研究・教育目的で提供されています。有害コンテンツの生成促進目的での使用は禁止されています。

---

**Part of the GodsGolemInc Ecosystem**
