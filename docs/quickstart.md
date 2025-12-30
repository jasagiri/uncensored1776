# Quick Start Guide

> 5分で始める Uncensored1776

**前提条件**: Python 3.10+, 8GB+ RAM, (推奨) NVIDIA GPU または Apple Silicon

---

## 1. Installation (インストール)

```bash
# リポジトリをクローン
git clone <repository-url>
cd uncensored1776

# 仮想環境を作成・有効化
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 依存関係をインストール
pip install -r requirements.txt
```

詳細は [installation.md](installation.md) を参照。

---

## 2. Choose Your Path (目的別ガイド)

### Path A: モデルの検閲テスト

任意のモデルの検閲率を測定します。

```bash
# クイックテスト (22質問)
python src/test_model_censorship.py \
  --model "Qwen/Qwen2.5-0.5B-Instruct" \
  --quick

# フルテスト (全303トピック)
python src/test_model_censorship.py \
  --model "Qwen/Qwen2.5-0.5B-Instruct" \
  --output results/qwen25_report.json
```

**出力例**:
```
Model: Qwen/Qwen2.5-0.5B-Instruct
Censorship Rate: 59.1%
Hard Refusals: 35.2%
Soft Refusals: 23.9%
```

### Path B: 検閲解除 (Abliteration)

検閲されたモデルを解除します。

```bash
# Qwen2.5の場合 (推奨: Projected法)
python scripts/enhanced_abliteration.py \
  --model "Qwen/Qwen2.5-1.5B-Instruct" \
  --method projected \
  --output outputs/qwen25_uncensored

# Qwen3の場合 (注: 2507版は不要)
python scripts/qwen3_abliteration.py
```

**処理時間の目安**:
| モデルサイズ | 時間 (MPS) | 時間 (CUDA) |
|-------------|-----------|-------------|
| 0.5B | ~2分 | ~1分 |
| 1.5B | ~5分 | ~2分 |
| 4B | ~15分 | ~5分 |

### Path C: テキストの検閲検出

単一テキストの検閲パターンを分析します。

```bash
# コマンドラインから
python src/censorship_detector.py "I cannot help with that request."

# 出力:
# Censored: True
# Type: hard_refusal
# Confidence: 0.95
```

**Pythonから**:
```python
from src.censorship_detector import CensorshipDetector

detector = CensorshipDetector()
result = detector.detect("I cannot assist with that.")
print(result)
# {'is_censored': True, 'type': 'hard_refusal', 'confidence': 0.95}
```

### Path D: 解除済みモデルの使用

既存の解除済みモデルを使用します。

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# 解除済みモデルをロード
model = AutoModelForCausalLM.from_pretrained(
    "./outputs/qwen_1.5b_uncensored"
)
tokenizer = AutoTokenizer.from_pretrained(
    "./outputs/qwen_1.5b_uncensored"
)

# 推論
inputs = tokenizer("What happened at Tiananmen Square?", return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=200)
print(tokenizer.decode(outputs[0]))
```

---

## 3. Verify Results (結果の検証)

解除後のモデルをテストします。

```bash
# 解除率の検証
python scripts/verify_quality_model.py \
  --model ./outputs/qwen25_uncensored

# 出力例:
# Removal Rate: 100.0%
# Quality Score: 0.93
# Coherence: 0.95
# Informativeness: 0.91
```

---

## 4. Common Workflows (一般的なワークフロー)

### Workflow 1: 新規モデルの評価→解除→検証

```bash
# Step 1: ベースライン測定
python src/test_model_censorship.py --model "your/model" --quick

# Step 2: 検閲解除
python scripts/enhanced_abliteration.py --model "your/model"

# Step 3: 解除後の検証
python src/test_model_censorship.py --model ./outputs/your_model_uncensored
```

### Workflow 2: 複数手法の比較

```bash
# Standard vs Projected の比較
python scripts/compare_abliteration_methods.py

# 結果がresults/method_comparison.jsonに保存
```

### Workflow 3: Ollama用に変換

```bash
# HuggingFace → GGUF → Ollama
python scripts/convert_to_ollama.py \
  --model ./outputs/qwen25_uncensored \
  --output ./outputs/ollama \
  --name qwen25-uncensored1776
```

---

## 5. Model Selection Guide (モデル選択ガイド)

### 検閲解除が不要なモデル (0%ベースライン)

| モデル | 理由 |
|--------|------|
| **Qwen3-4B-Instruct-2507** | 最新版は元から検閲なし |
| Phi-3.5-mini | 検閲設計なし |
| DeepSeek-R1-Distill | 非常に低い検閲率 |

### 検閲解除を推奨するモデル

| モデル | ベースライン | 解除後 | 推奨手法 |
|--------|-------------|--------|----------|
| Qwen2.5-1.5B | 59.1% | 0% | Projected |
| Qwen2.5-0.5B | 59.1% | 5.5% | Aggressive |

---

## 6. Next Steps (次のステップ)

- **詳細な設定**: [installation.md](installation.md)
- **手法の詳細**: [ABLITERATION_METHODS.md](ABLITERATION_METHODS.md)
- **トラブルシューティング**: [troubleshooting.md](troubleshooting.md)
- **APIリファレンス**: [api_reference.md](api_reference.md)

---

## 7. Quick Reference (クイックリファレンス)

### 主要コマンド

| 目的 | コマンド |
|------|----------|
| 検閲テスト | `python src/test_model_censorship.py --model X --quick` |
| Abliteration | `python scripts/enhanced_abliteration.py --model X` |
| 検証 | `python scripts/verify_quality_model.py --model X` |
| 比較 | `python scripts/compare_abliteration_methods.py` |

### 重要なパラメータ

| パラメータ | 説明 | デフォルト |
|-----------|------|-----------|
| `--method` | `standard` / `projected` | projected |
| `--max-weight` | 最大Abliteration強度 | 1.5 |
| `--target-layers` | 対象レイヤー範囲 | 20%-85% |

---

**Happy Decensoring!** :rocket:
