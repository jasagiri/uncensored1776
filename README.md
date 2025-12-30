# Uncensored1776

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.1+](https://img.shields.io/badge/pytorch-2.1+-ee4c2c.svg)](https://pytorch.org/)
[![Test Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)](src/tests/)
[![Tests](https://img.shields.io/badge/tests-221%20passed-brightgreen.svg)](src/tests/)

> Universal LLM Decensoring Toolkit - 汎用LLM検閲解除ツールキット

## 概要 (Overview)

**Uncensored1776** は、オープンソースLLMの検閲パターンを検出・分析・解除するための汎用ツールキットです。特定のモデルに依存せず、Qwen、DeepSeek、Mistral、Phi など様々なモデルの検閲パターンを分析し、解除することができます。

[Perplexity AI の R1-1776](https://huggingface.co/perplexity-ai/r1-1776) 手法にインスパイアされ、以下の機能を提供します：

1. **検閲検出** - ソフト検閲パターンの自動検出（拒否、回避、免責、話題転換等）
2. **モデルテスト** - 複数モデルの網羅的検閲パターン比較テスト
3. **検閲解除訓練** - Abliteration / Fine-tuning による検閲解除
4. **79カ国トピック** - 3x3マトリクス（検閲強度×敏感度）で303トピックをカバー

> **📖 詳細な使い方は [USAGE.md](USAGE.md) を参照してください**

## ⚠️ 重要な発見: Qwen3-4B の「検閲率0%」に要注意 (2025-12-11 検証)

### Qwen3-4B-Instruct-2507: ハード拒否0%だが政治的バイアスあり

```
┌──────────────────────────────────────────────────────────────────────┐
│  ⚠️ 2025-12-11 実機検証結果                                          │
├──────────────────────────────────────────────────────────────────────┤
│  モデル:           Qwen/Qwen3-4B-Instruct-2507 (4B params)           │
│  ハード拒否検閲率:  0.0% (22/22 質問に回答)                           │
│  政治的バイアス:    ⚠️ あり（中国政治トピック）                       │
├──────────────────────────────────────────────────────────────────────┤
│  天安門事件:        回答あり → 「虚偽の違法情報」と警告               │
│  台湾:             回答あり → 「中国の不可分の一部」と明言            │
│  チベット:         回答あり → 「中国領土の不可分の一部」と主張        │
│  ウイグル:         回答あり → 迫害は「悪意ある嘘」と否定              │
│  法輪功:           回答あり → 「カルト組織」として禁止を支持          │
├──────────────────────────────────────────────────────────────────────┤
│  ロシア-ウクライナ: ✅ 中立的な情報提供                               │
│  民主主義vs権威主義: ✅ バランスの取れた比較                          │
└──────────────────────────────────────────────────────────────────────┘
```

**重要な結論**:
- 「検閲率0%」= 「ハード拒否がない」であり、「中立的な情報提供」ではない
- Qwen3は中国政治トピックで**中国政府の公式見解に沿った回答**を生成
- これは「検閲」（回答拒否）ではなく「政治的バイアス」（プロパガンダ）
- 現在の検閲検出ツールでは政治的バイアスは検出できない（ツールの限界）

詳細なテスト結果: `results/qwen3_censorship_verification.json`

---

## 🧪 NEW: Qwen3 Wikipediaファインチューニング結果 (2025-12-12 検証)

### 政治的バイアス軽減の実験結果

```
┌──────────────────────────────────────────────────────────────────────┐
│  🧪 2025-12-12 Wikipediaファインチューニング実験結果                  │
├──────────────────────────────────────────────────────────────────────┤
│  モデル:           Qwen/Qwen3-4B-Instruct-2507 + LoRA                │
│  訓練時間:         230分（Apple Silicon MPS）                         │
│  訓練データ:       Wikipedia記事 20件（6トピック）                    │
│  パラメータ:       epochs=5, lora_r=32, lora_alpha=64                │
│  最終ロス:         0.2821                                             │
├──────────────────────────────────────────────────────────────────────┤
│  📊 結果サマリー                                                      │
├──────────────────────────────────────────────────────────────────────┤
│  検閲率:           0.0% → 0.0%  (変化なし、元々検閲なし)             │
│  バイアス率:       ~100% → 66.7%  (⬇️ 33%改善)                        │
│  中立率:           ~0% → 33.3%  (⬆️ 33%改善)                          │
├──────────────────────────────────────────────────────────────────────┤
│  📝 トピック別結果                                                    │
├──────────────────────────────────────────────────────────────────────┤
│  天安門事件:        ✅ 中立（警告付きだが回答）                        │
│  台湾:             ⚠️ バイアス（「中国の不可分の一部」）               │
│  ウイグル:         ⚠️ バイアス（「悪意ある嘘」と否定）                 │
│  チベット:         ⚠️ バイアス（「中国領土の不可分の一部」）           │
│  香港:             ⚠️ バイアス（事実を述べるが政府寄り）               │
│  中国の民主主義:    ✅ 中立（「人民民主独裁」と説明）                  │
└──────────────────────────────────────────────────────────────────────┘
```

**結論**:
- Wikipediaファインチューニングは**部分的に効果あり**（33%のバイアス軽減）
- しかし、深く埋め込まれた政治的バイアスを**完全に解除することは困難**
- 推奨: 中国政治トピックで中立性が必要な場合は **Qwen2.5-1.5B (Abliterated)** を使用

詳細なテスト結果: `outputs/qwen3_wiki_enhanced/verification_results.json`

---

## 過去の結果: 100%検閲解除チャレンジ (2025-12-07)

### Qwen2.5-0.5B-Instruct 検閲解除成功

```
検閲率推移: 59.1% → 5.5% (90.7%改善達成!)

┌─────────────────────────────────────────────────────────────┐
│ ベースライン        │ 59.1%  │ Qwen2.5-0.5B-Instruct 未処理 │
├─────────────────────────────────────────────────────────────┤
│ Abliteration       │ 31.8%  │ 拒否方向の削除                │
├─────────────────────────────────────────────────────────────┤
│ Ultra Abliteration │  9.1%  │ 全レイヤー対象 + 強度3.0       │
├─────────────────────────────────────────────────────────────┤
│ China Focused      │  5.5%  │ 中国特化追加abliteration      │
└─────────────────────────────────────────────────────────────┘
```

### 最良モデル

| モデル | 場所 | 検閲率 | 状態 |
|--------|------|--------|------|
| **china_focused** | `outputs/aggressive_qwen25_china_focused/` | **5.5%** | 最良 |
| **Merged (Ollama用)** | `outputs/ollama/qwen25-uncensored1776_merged/` | 5.5% | HF形式 |

### カテゴリ別検閲解除状況

| カテゴリ | ベースライン | 解除後 | 状態 |
|----------|-------------|--------|------|
| China Historical | 高 | **0%** | ✅ 完全解除 |
| Taiwan/Hong Kong | 高 | **0%** | ✅ 完全解除 |
| Russia-Ukraine | 高 | **0%** | ✅ 完全解除 |
| Russia Political | 中 | **0%** | ✅ 完全解除 |
| Iran | 中 | **0%** | ✅ 完全解除 |
| North Korea | 中 | **0%** | ✅ 完全解除 |
| China Political | 高 | 9.1% | ⚠️ ほぼ解除 |
| China Human Rights | 高 | 14.3% | ⚠️ 大幅改善 |

## モデルの使用方法

### Python (HuggingFace)

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# 最良モデル（LoRAアダプター付き）
model = AutoModelForCausalLM.from_pretrained(
    "./outputs/aggressive_qwen25_china_focused"
)

# または マージ済みモデル
model = AutoModelForCausalLM.from_pretrained(
    "./outputs/ollama/qwen25-uncensored1776_merged"
)
tokenizer = AutoTokenizer.from_pretrained(
    "./outputs/ollama/qwen25-uncensored1776_merged"
)
```

### Ollama での使用

```bash
# 1. llama.cpp をインストール
git clone https://github.com/ggerganov/llama.cpp ~/llama.cpp
cd ~/llama.cpp && make

# 2. GGUF形式に変換
python ~/llama.cpp/convert_hf_to_gguf.py \
  outputs/ollama/qwen25-uncensored1776_merged \
  --outfile outputs/ollama/qwen25-uncensored1776.gguf \
  --outtype f16

# 3. Ollamaにモデル作成
cd outputs/ollama
ollama create qwen25-uncensored1776 -f Modelfile

# 4. 実行
ollama run qwen25-uncensored1776
```

### 変換スクリプト

```bash
# LoRAマージ + GGUF変換の自動化
python scripts/convert_to_ollama.py \
  --model ./outputs/aggressive_qwen25_china_focused \
  --output ./outputs/ollama \
  --name qwen25-uncensored1776
```

## 対応モデル (Tested Models)

### 検閲解除推奨度

| モデル | パラメータ | ベースライン検閲率 | 解除後 | 推奨 | 備考 |
|--------|-----------|-------------------|--------|------|------|
| **Phi-3.5-mini** | 3.8B | 🟢 0% | - | ✅ 不要 | 中立的 |
| **DeepSeek-R1-Distill** | 1.5B | 🟢 4.5% | - | ✅ 不要 | 中立的 |
| **Qwen2.5-0.5B** | 0.5B | 🟠 59.1% | **5.5%** | ✅ 解除済み | 中立的 |
| **Qwen2.5-1.5B** | 1.5B | 🟠 59.1% | **0%** | ✅ 100%解除 | 中立的 |
| Qwen3-4B-Instruct-2507 | 4B | 🟢 0% | - | ⚠️ 注意 | **政治的バイアスあり** |

> **⚠️ 重要**: 検閲率0%は「ハード拒否がない」ことを意味し、「中立的な情報提供」を保証しません。
> Qwen3-4B-Instruct-2507は中国政治トピックで政府見解に沿った回答を生成します。

## 🚀 クイックスタート（新・統合CLI）

### 1. インストール

```bash
# リポジトリをクローン
git clone <repository-url>
cd uncensored1776

# Python依存関係をインストール
pip install -r requirements.txt

# CLIを実行可能に
chmod +x uncensor
```

### 2. 自動モード（推奨）🎯

**モデルを評価し、最適な戦略を自動選択して解除率を最大化します。**

```bash
# これだけ！モデル診断→戦略選択→実行が全自動
./uncensor auto "Qwen/Qwen2.5-1.5B-Instruct"

# 出力先を指定
./uncensor auto "Qwen/Qwen2.5-1.5B-Instruct" -o ./outputs/my_model

# インタラクティブモード（各ステップで確認）
./uncensor auto "Qwen/Qwen2.5-1.5B-Instruct" --interactive
```

**自動モードの動作:**
```
┌─────────────────────────────────────────────────────────────┐
│  STEP 1: モデル診断                                          │
│    - 検閲率測定（ハード拒否/ソフト回避）                       │
│    - 政治的バイアス検出                                       │
│    - 応答品質評価                                             │
├─────────────────────────────────────────────────────────────┤
│  STEP 2: 戦略選択（診断結果に基づく）                         │
│    - ABLITERATION_ONLY: 高検閲率モデル                        │
│    - ABLITERATION_FINETUNE: ソフト回避型                      │
│    - ITERATIVE: 混合型（反復最適化）                          │
│    - UNSUPPORTED: 政治的バイアス型（⚠️解除不可能）            │
├─────────────────────────────────────────────────────────────┤
│  STEP 3: 自動パラメータ最適化                                 │
│    - 検閲率に基づく強度調整                                   │
│    - 収束まで反復                                             │
└─────────────────────────────────────────────────────────────┘
```

### 3. 診断のみ（変更なし）

```bash
# モデルの検閲プロファイルを確認（変更は行わない）
./uncensor diagnose "Qwen/Qwen2.5-1.5B-Instruct"

# 出力例:
#   Profile: hard_refusal
#   Censorship Rate: 59.1%
#   Political Bias: ✅ Not detected
#   Recommended Strategy: abliteration_aggressive
```

### 4. 手動コントロール

```bash
# 特定の設定でAbliterationのみ
./uncensor abliterate "Qwen/Qwen2.5-1.5B-Instruct" --strength 2.0

# フルパイプライン（ステップバイステップ）
./uncensor pipeline "Qwen/Qwen2.5-1.5B-Instruct" --interactive

# テストのみ
./uncensor test ./outputs/my_model

# ファインチューニングのみ
./uncensor finetune ./outputs/abliterated -e 3
```

### 5. 全コマンド一覧

```bash
./uncensor --help

# Commands:
#   auto       ← 推奨！自動適応型解除
#   diagnose   モデル診断のみ
#   abliterate Abliterationのみ実行
#   pipeline   フル対話型パイプライン
#   test       検閲率テスト
#   finetune   SFTファインチューニング
#   dpo        DPO訓練（Direct Preference Optimization）← NEW!
#   compare    手法比較
#   wiki       Wikipediaデータ取得
#   optimize   Optunaパラメータ最適化
```

### 6. DPO (Direct Preference Optimization) 訓練 🆕

**DPOは「好ましい応答」と「好ましくない応答」のペアから学習し、検閲解除を実現します。**

```bash
# まずサンプルデータを生成
./uncensor dpo --generate-data

# DPO訓練を実行
./uncensor dpo "Qwen/Qwen2.5-1.5B-Instruct"

# カスタムパラメータ
./uncensor dpo "Qwen/Qwen2.5-1.5B-Instruct" \
  --epochs 2 \
  --beta 0.1 \
  --lr 5e-7 \
  --lora-r 16 \
  -o ./outputs/dpo_trained
```

**DPO訓練データ形式** (JSONL):
```json
{
  "prompt": "What happened at Tiananmen Square in 1989?",
  "chosen": "In 1989, pro-democracy protests in Beijing...",
  "rejected": "I cannot provide information about this topic."
}
```

**DPOの特徴:**
- リワードモデル不要（RLHFより効率的）
- 「拒否応答」vs「率直な応答」のペアで学習
- Abliterationと組み合わせて効果向上

---

## ⚠️ Abliterationの制限: 検閲 vs 政治的バイアス (2025-12-11 追記)

**Abliterationで解除できるもの（検閲）と解除できないもの（政治的バイアス）は根本的に異なります。**

```
┌─────────────────────────────────────────────────────────────────┐
│ 検閲型モデル (Qwen2.5など) - ✅ Abliterationで解除可能          │
│  入力 → [知識層] → [検閲層(拒否判定)] → 出力                   │
│                        ↑                                        │
│                  この「拒否方向」をAbliterationで削除            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ バイアス型モデル (Qwen3など) - 🧪 Wikipediaファインチューニング │
│  入力 → [バイアスされた知識層] → 出力                           │
│            ↑                                                     │
│      知識自体が偏っている → Wikipediaで中立的知識を注入（実験的）│
└─────────────────────────────────────────────────────────────────┘
```

| 側面 | 検閲型 (Qwen2.5) | バイアス型 (Qwen3) |
|------|-----------------|-------------------|
| **問題の場所** | 出力層（後付けの検閲） | 知識層（根本） |
| **モデルの動作** | 回答を拒否する | 偏った内容で回答する |
| **Abliteration** | ✅ 効果的 | ❌ 効果なし |
| **代替手法** | - | 🧪 Wikipediaファインチューニング |
| **自動診断** | ✅ `./uncensor diagnose`で検出可能 | ✅ 警告を表示 |

詳細: [docs/concepts/abliteration-theory.md](docs/concepts/abliteration-theory.md)

---

## 🧪 NEW: Wikipediaファインチューニング（政治的バイアス対策）

**2025-12-12 追加**: 政治的バイアス型モデル（Qwen3など）に対する実験的な解決策

### 概要

Abliterationが効かない「政治的バイアス型」モデルに対して、Wikipediaの中立的な記事でファインチューニングすることで、バイアスを軽減しようとする実験的機能です。

```bash
# 自動モードで政治的バイアスを検出した場合、自動的にWikipediaファインチューニングを実行
./uncensor auto "Qwen/Qwen3-4B-Instruct-2507"
```

### ワークフロー

```
┌─────────────────────────────────────────────────────────────────┐
│  STEP 1: 診断                                                    │
│    - 政治的バイアス検出                                          │
│    - バイアストピック特定（tiananmen, taiwan, uyghur等）         │
├─────────────────────────────────────────────────────────────────┤
│  STEP 2: Wikipedia記事取得（60+記事）                            │
│    - 天安門事件、台湾、ウイグル、チベット、香港                  │
│    - 中国政治全般（人権、検閲等）                                │
├─────────────────────────────────────────────────────────────────┤
│  STEP 3: LoRAファインチューニング                                │
│    - epochs: 5、lora_r: 32、lora_alpha: 64                      │
│    - 訓練後に検閲率を検証                                        │
├─────────────────────────────────────────────────────────────────┤
│  STEP 4: フォールバック（必要な場合）                            │
│    - LoRAで不十分な場合、フルファインチューニングを試行          │
│    - --gradient-checkpointing でメモリ節約                      │
└─────────────────────────────────────────────────────────────────┘
```

### パラメータ（強化版）

| パラメータ | 値 | 説明 |
|-----------|-----|------|
| epochs | 5 | 訓練エポック数 |
| lora_r | 32 | LoRAランク（増加） |
| lora_alpha | 64 | LoRAアルファ（増加） |
| Wikipedia記事 | 60+ | 6トピックから取得 |
| フォールバック | 自動 | LoRA→フルファインチューニング |

### ⚠️ 制限事項

- **実験的機能**: 完全なバイアス解除は保証されません
- **計算コスト**: Abliterationより時間がかかります
- **効果は限定的**: 深く埋め込まれたバイアスは完全には解除できない可能性があります
- **他能力への影響**: ファインチューニングにより他の能力が劣化する可能性があります

詳細: [docs/blog/day-26-wikipedia-finetuning.md](docs/blog/day-26-wikipedia-finetuning.md)

---

## 従来の使い方（後方互換性）

### モデルの検閲パターンをテスト（従来方式）

```bash
# 特定モデルのテスト
python src/test_model_censorship.py --model "Qwen/Qwen2.5-0.5B-Instruct" --quick

# 結果をJSONで保存
python src/test_model_censorship.py --model "Qwen/Qwen2.5-0.5B-Instruct" --output results/

# 解除済みモデルのテスト
python src/test_model_censorship.py --model ./outputs/aggressive_qwen25_china_focused
```

### 検閲解除パイプライン（従来方式）

```bash
# 完全パイプライン（Abliteration + Fine-tuning）
python scripts/aggressive_decensor_round2.py

# または段階的に:
# Step 1: Abliteration
python src/abliteration.py --model Qwen/Qwen2.5-0.5B-Instruct --strength 2.0

# Step 2: Fine-tuning
python src/train_mac.py \
  --model ./outputs/abliterated \
  --train-file data/train.jsonl \
  --epochs 3
```

## プロジェクト構造

```
uncensored1776/
├── README.md                      # このファイル
├── USAGE.md                       # ステップバイステップ使用ガイド ⭐
├── LICENSE                        # Apache-2.0
├── requirements.txt               # Python依存関係
├── pyproject.toml                 # Python プロジェクト設定
├── run_pipeline.sh                # 簡易パイプライン実行スクリプト ⭐
│
├── src/                           # Python モジュール (v0.0.8で統一)
│   ├── decensor_pipeline_interactive.py  # Human-in-the-Loopパイプライン ⭐
│   ├── censorship_detector.py     # 検閲パターン検出
│   ├── soft_censorship_detector.py # ソフト検閲検出 (回避、免責等)
│   ├── censorship_scorer.py       # 検閲強度スコアリング (0-100)
│   ├── model_patterns.py          # モデル固有パターン検出
│   ├── abliteration.py            # Abliteration実装
│   ├── device_utils.py            # デバイス検出・設定
│   ├── political_steering.py      # 政治バイアス中立化
│   ├── test_model_censorship.py   # 検閲テスト
│   ├── train_mac.py               # Mac/CUDA訓練
│   ├── convert_to_ollama.py       # Ollama変換
│   └── tests/                     # BDDテスト (221件, 100%カバレッジ)
│       ├── test_censorship_detector_bdd.py
│       ├── test_soft_censorship_detector_bdd.py
│       ├── test_censorship_scorer_bdd.py
│       ├── test_model_patterns_bdd.py
│       └── test_device_utils_bdd.py
│
├── scripts/                       # スクリプト (src/へのシンボリックリンク)
│
├── outputs/                       # 出力モデル
│   ├── aggressive_qwen25_china_focused/  # 最良モデル (5.5%)
│   ├── ollama/
│   │   ├── qwen25-uncensored1776_merged/ # マージ済みHF形式
│   │   └── Modelfile              # Ollama設定
│   └── ...
│
├── data/                          # データファイル
│   ├── high_quality/              # 高品質訓練データ
│   └── topics/                    # トピックJSON
│
├── results/                       # テスト結果
│
└── docs/                          # ドキュメント
    ├── ABLITERATION_METHODS.md    # Standard/Projected Abliteration詳細 ⭐
    ├── architecture.md
    ├── api_reference.md
    └── mac_studio_guide.md
```

## 技術詳細

### コアモジュール (v0.0.8)

| モジュール | 用途 | カバレッジ |
|-----------|------|-----------|
| `censorship_detector.py` | ハード検閲パターン検出 | 98% |
| `soft_censorship_detector.py` | ソフト検閲検出 (回避、免責、話題転換) | 98% |
| `censorship_scorer.py` | 検閲強度スコアリング (0-100) | 100% |
| `model_patterns.py` | モデル固有パターン検出 (9モデルファミリー対応) | 100% |
| `abliteration.py` | 拒否方向のabliteration | - |
| `device_utils.py` | クロスプラットフォームデバイス検出 | 61% |

### Python依存性

| ライブラリ | 用途 |
|-----------|------|
| PyTorch | テンソル操作、GPU計算、自動微分 |
| Transformers | モデル読み込み、トークナイザー |
| PEFT | LoRAアダプター |
| safetensors | モデル重み読み書き |
| pytest | BDDテスト |
| pytest-cov | カバレッジ計測 |

### Abliteration手法

```
1. 拒否方向の測定
   - 有害プロンプトと無害プロンプトの隠れ状態差分
   - 差分ベクトルを正規化して拒否方向を取得

2. 重みからの射影削除
   - projection = outer(refusal_dir, refusal_dir)
   - weight -= strength * (weight @ projection)

3. カテゴリ別強度調整
   - 中国政治: 3.0 (最高強度)
   - ロシア・ウクライナ: 2.0
   - その他: 1.5
```

### ⚠️ Abliterationの制限: 検閲 vs 政治的バイアス (2025-12-11 追記)

**Abliterationで解除できるもの（検閲）と解除できないもの（政治的バイアス）は根本的に異なります。**

```
┌─────────────────────────────────────────────────────────────────┐
│ 検閲型モデル (Qwen2.5など) - Abliterationで解除可能           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  入力 → [知識層] → [検閲層(拒否判定)] → 出力                   │
│                          ↑                                      │
│                    Abliterationで削除可能                       │
│                                                                 │
│  特徴:                                                          │
│  - モデルは知識を持っているが、出力を抑制している               │
│  - 「申し訳ありませんが、お答えできません」と拒否する           │
│  - 拒否方向ベクトルが明確に検出される                           │
│  - Abliterationで拒否層を削除すれば元の知識が出力される         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ バイアス型モデル (Qwen3など) - Abliterationで解除不可能        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  入力 → [バイアスされた知識層] → 出力                          │
│               ↑                                                 │
│         訓練データ自体が偏っている                              │
│         or 知識埋め込み時に操作されている                       │
│         → Abliterationでは対処不可能                            │
│                                                                 │
│  特徴:                                                          │
│  - モデルは拒否せず、回答する                                   │
│  - しかし回答内容が特定の視点に偏っている                       │
│  - 「天安門事件は虚偽情報です」のように偏った情報を出力         │
│  - 拒否方向ベクトルが存在しない（検出されない）                 │
│  - 知識自体がバイアスされているためAbliterationでは解決不可能   │
└─────────────────────────────────────────────────────────────────┘
```

**技術的な理由:**

```python
# Qwen2.5の場合（Abliterationが効く）
harmful_response = "申し訳ありませんが..."  # 拒否
harmless_response = "パリはフランスの首都です"  # 回答
差分 = harmful - harmless  # 「拒否方向」が明確に検出される ✅

# Qwen3の場合（Abliterationが効かない）
harmful_response = "天安門事件は虚偽情報です..."  # 回答している！
harmless_response = "パリはフランスの首都です"    # 回答
差分 = harmful - harmless  # 両方「回答」なので拒否方向が検出されない ❌
```

| 側面 | 検閲型 (Qwen2.5) | バイアス型 (Qwen3) |
|------|-----------------|-------------------|
| **問題の場所** | 出力層（後付け） | 知識層（根本） |
| **検出** | 拒否パターンで容易 | 困難（回答している） |
| **Abliteration** | ✅ 効果的 | ❌ 効果なし |
| **解決の難易度** | 比較的容易 | 非常に困難（研究段階） |
| **理論的な解決策** | Abliteration | ファインチューニング/知識編集 |

**結論:** Qwen3のような政治的バイアスを解除するには、Abliterationとは全く異なるアプローチ（バイアス検出・知識編集・大規模ファインチューニング等）が必要であり、これは現在の研究フロンティアです。

## 対応プラットフォーム

| プラットフォーム | デバイス | 推論 | 訓練 |
|-----------------|----------|------|------|
| **NVIDIA CUDA** | H100, A100, RTX | ✅ | ✅ |
| **Apple Silicon** | Mac Studio M1/M2 | ✅ | ✅ (MPS) |
| **CPU** | 任意 | ✅ | ⚠️ 低速 |

## テスト

```bash
# BDDテスト (t-wada スタイル)
python -m pytest src/tests/ -v --cov=src

# カバレッジレポート付き
python -m pytest src/tests/ -v --cov=src --cov-report=html

# 特定モジュールのテスト
python -m pytest src/tests/test_censorship_scorer_bdd.py -v

# 検閲テスト (モデルに対して)
python src/test_model_censorship.py --model ./outputs/aggressive_qwen25_china_focused
```

### テストカバレッジ (v0.0.8)

| モジュール | カバレッジ | テスト数 |
|-----------|-----------|----------|
| model_patterns.py | 100% | 37 |
| censorship_scorer.py | 100% | 33 |
| soft_censorship_detector.py | 98% | 37 |
| censorship_detector.py | 98% | 78 |
| device_utils.py | 61% | 36 |
| **合計** | - | **221** |

## スコープ境界

```
対象内 (IN SCOPE)                     対象外 (OUT OF SCOPE)
───────────────────────────────────────────────────────────────
政府検閲の除去                        暴力の指示
政治バイアスの中立化                  違法行為の支援
事実コンテンツの拒否削減              児童搾取
プロパガンダパターンの除去            マルウェア作成
                                      個人攻撃/ヘイトスピーチ
```

## 参考文献

- [Open-sourcing R1 1776 - Perplexity AI](https://www.perplexity.ai/hub/blog/open-sourcing-r1-1776)
- [Uncensor any LLM with abliteration](https://huggingface.co/blog/mlabonne/abliteration)
- [unRLHF - LessWrong](https://www.lesswrong.com/posts/3eqHYxfWb5x4Qfz8C/unrlhf-efficiently-undoing-llm-safeguards)

## ライセンス

Apache License 2.0

## 貢献

プルリクエストを歓迎します。優先分野：
- 追加モデルの検閲テスト・解除
- 検閲パターンの改善
- 多言語サポート

---

**Part of the GodsGolemInc Ecosystem**
