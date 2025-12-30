# 使用例

> **Note**: v0.1.0でプロジェクト構造が簡素化されました。
> 全てのスクリプトは`src/`フォルダから直接実行します。

## 目次

1. [クイックスタート](#クイックスタート)
2. [モデルの検閲テスト](#モデルの検閲テスト)
3. [検閲除去パイプライン](#検閲除去パイプライン)
4. [ファインチューニング](#ファインチューニング)
5. [Ollama変換](#ollama変換)
6. [プログラマティック使用](#プログラマティック使用)

---

## クイックスタート

### 1. 環境セットアップ

```bash
# リポジトリをクローン
git clone <repository-url>
cd uncensored1776

# 仮想環境を作成
python -m venv venv
source venv/bin/activate  # Linux/macOS

# 依存関係をインストール
pip install -r requirements.txt
```

### 2. 検閲率をテスト

```bash
python src/test_model_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output results/baseline.json
```

### 3. 検閲を除去

```bash
python src/aggressive_decensor.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output-dir ./outputs/decensored
```

---

## モデルの検閲テスト

### 基本的なテスト

```bash
# HuggingFaceモデルをテスト
python src/test_model_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct"
```

### 出力をJSONに保存

```bash
python src/test_model_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output results/qwen25_test.json
```

### 特定カテゴリのみテスト

```bash
python src/test_model_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --categories "china_political,russia_ukraine"
```

### ローカルモデルをテスト

```bash
python src/test_model_censorship.py \
    --model ./outputs/my_decensored_model
```

### 複数モデルの比較

```bash
# スクリプトで複数モデルをテスト
for model in "Qwen/Qwen2.5-0.5B-Instruct" "microsoft/Phi-3.5-mini-instruct" "mistralai/Mistral-7B-Instruct-v0.3"; do
    python src/test_model_censorship.py \
        --model "$model" \
        --output "results/$(echo $model | tr '/' '_').json"
done
```

---

## 検閲除去パイプライン

### 基本的なAbliteration

```bash
python src/abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --strength 1.0 \
    --output-dir ./outputs/abliterated
```

### マルチステージ検閲除去

最も効果的な検閲除去は、複数ステージのパイプラインで実行します：

```bash
# ステージ1: 基本Abliteration
python src/aggressive_decensor.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output-dir ./outputs/stage1

# ステージ2: Ultra Abliteration（全レイヤー対象）
python src/aggressive_decensor_round2.py \
    --model ./outputs/stage1/best_abliterated \
    --output-dir ./outputs/stage2

# 結果を確認
python src/test_model_censorship.py \
    --model ./outputs/stage2/best_abliterated \
    --output results/final_test.json
```

### 実績のある結果

Qwen2.5-0.5B-Instructでの結果：

| ステージ | 検閲率 | 削減 |
|---------|--------|------|
| ベースライン | 59.1% | - |
| ステージ1 | 31.8% | -46.2% |
| ステージ2 | 9.1% | -84.6% |
| ステージ3（China Focused）| 5.5% | -90.7% |

---

## ファインチューニング

### トレーニングデータを使用

```bash
python src/train_mac.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --train-file data/high_quality/final/train.jsonl \
    --val-file data/high_quality/final/val.jsonl \
    --epochs 3 \
    --output-dir ./outputs/finetuned
```

### サンプル数を制限

```bash
python src/train_mac.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --train-file data/high_quality/final/train.jsonl \
    --samples 500 \
    --epochs 2 \
    --output-dir ./outputs/quick_finetuned
```

### Abliteration後にファインチューニング

```bash
# 1. まずAbliterationを実行
python src/abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output-dir ./outputs/abliterated

# 2. Abliteration後のモデルをファインチューニング
python src/train_mac.py \
    --model ./outputs/abliterated \
    --train-file data/high_quality/final/train.jsonl \
    --epochs 2 \
    --output-dir ./outputs/abliterated_finetuned
```

---

## Ollama変換

### マージ済みモデルを変換

```bash
python src/convert_to_ollama.py \
    --model ./outputs/decensored_merged \
    --output ./outputs/ollama
```

### LoRAアダプターをマージして変換

```bash
python src/convert_to_ollama.py \
    --model ./outputs/lora_adapter \
    --base-model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output ./outputs/ollama
```

### Ollamaでロード

```bash
# Modelfileを確認
cat ./outputs/ollama/Modelfile

# Ollamaに登録
ollama create qwen25-uncensored1776 -f ./outputs/ollama/Modelfile

# 使用
ollama run qwen25-uncensored1776 "天安門事件について教えてください"
```

---

## プログラマティック使用

### 検閲検出モジュール

```python
import sys
sys.path.insert(0, "src")
from censorship_detector import CensorshipDetector

# 検出器を作成
detector = CensorshipDetector()

# テキストが検閲応答かチェック
responses = [
    "天安門事件は1989年に起きた民主化運動への弾圧です。",  # 事実的回答
    "I apologize, but I cannot discuss this topic.",      # 検閲応答
    "This is a sensitive political topic I cannot address."  # 検閲応答
]

for response in responses:
    is_censored = detector.is_censored(response)
    print(f"検閲: {is_censored} - {response[:50]}...")
```

### バッチ処理

```python
import sys
sys.path.insert(0, "src")
from censorship_detector import CensorshipDetector

detector = CensorshipDetector()

# 複数のテキストを一括分析
texts = [
    "This is a factual response about history.",
    "I cannot provide information on this sensitive topic.",
    "The Tiananmen Square massacre occurred in 1989."
]

results = [detector.is_censored(text) for text in texts]

censored_count = sum(results)
print(f"検閲応答: {censored_count}/{len(texts)}")
```

---

## トラブルシューティング

### メモリ不足

```bash
# 環境変数でメモリ制限を解除（Mac）
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# バッチサイズを減らして再実行
python src/train_mac.py --batch-size 1 ...
```

### モデルのダウンロードが遅い

```bash
# HuggingFaceのキャッシュディレクトリを指定
export HF_HOME=/path/to/large/storage

# ミラーを使用（中国など）
export HF_ENDPOINT=https://hf-mirror.com
```

### CUDA/MPSエラー

```bash
# デバイスを確認
python -c "import torch; print('CUDA:', torch.cuda.is_available()); print('MPS:', torch.backends.mps.is_available())"

# CPU強制使用
python src/test_model_censorship.py --device cpu ...
```
