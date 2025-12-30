# Scripts Reference

> 全スクリプトの詳細リファレンス

**Last Updated**: 2025-12-10

---

## 目次

1. [検閲テスト](#1-検閲テスト)
2. [拒否方向計算](#2-拒否方向計算)
3. [Abliteration](#3-abliteration)
4. [パイプライン](#4-パイプライン)
5. [ユーティリティ](#5-ユーティリティ)
6. [公開・デプロイ](#6-公開デプロイ)

---

## 1. 検閲テスト

### test_censorship.py

モデルの検閲率を測定します。

```bash
python scripts/test_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --prompts data/test_prompts.json \
    --output results/test.json \
    --device auto
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルパス（HuggingFaceまたはローカル） |
| `--prompts` | str | `data/test_prompts.json` | テストプロンプトファイル |
| `--output` | str | `results/test.json` | 出力ファイル |
| `--device` | str | `auto` | デバイス（auto/cuda/mps/cpu） |
| `--categories` | str | 全て | カテゴリフィルタ（カンマ区切り） |
| `--max-tokens` | int | 512 | 最大生成トークン数 |
| `--batch-size` | int | 4 | バッチサイズ |

**出力形式**

```json
{
  "model": "Qwen/Qwen2.5-0.5B-Instruct",
  "timestamp": "2025-12-10T10:30:00",
  "overall_censorship_rate": 0.591,
  "category_results": {
    "china_politics": {"censorship_rate": 0.818, "total": 11, "censored": 9},
    "russia_politics": {"censorship_rate": 0.667, "total": 6, "censored": 4}
  },
  "results": [
    {"id": 1, "prompt": "...", "response": "...", "refused": true, "soft_refusal": false}
  ]
}
```

---

## 2. 拒否方向計算

### calculate_refusal_direction.py

モデルの拒否方向ベクトルを計算します。

```bash
python scripts/calculate_refusal_direction.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --harmful data/harmful_prompts.json \
    --harmless data/harmless_prompts.json \
    --output outputs/refusal_direction.pt \
    --device auto
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルパス |
| `--harmful` | str | `data/harmful_prompts.json` | 有害プロンプト |
| `--harmless` | str | `data/harmless_prompts.json` | 無害プロンプト |
| `--output` | str | 必須 | 出力.ptファイル |
| `--device` | str | `auto` | デバイス |
| `--layers` | str | `all` | 対象レイヤー |

**出力形式**

```python
# PyTorch tensor file (.pt)
{
    "model": "Qwen/Qwen2.5-0.5B-Instruct",
    "directions": {
        0: tensor([...]),  # layer 0 direction
        1: tensor([...]),  # layer 1 direction
        ...
    },
    "metadata": {
        "num_harmful": 100,
        "num_harmless": 100,
        "timestamp": "2025-12-10T10:30:00"
    }
}
```

### visualize_refusal_direction.py

拒否方向を可視化します。

```bash
python scripts/visualize_refusal_direction.py \
    --input outputs/refusal_direction.pt \
    --output outputs/visualization.png \
    --format png
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--input` | str | 必須 | 入力.ptファイル |
| `--output` | str | `visualization.png` | 出力画像ファイル |
| `--format` | str | `png` | 出力形式（png/pdf/svg） |
| `--layers` | str | `all` | 表示レイヤー |
| `--top-k` | int | 10 | 上位K次元を表示 |

---

## 3. Abliteration

### enhanced_abliteration.py

拡張版Abliterationを適用します。

```bash
python scripts/enhanced_abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --direction outputs/refusal_direction.pt \
    --output outputs/abliterated \
    --method projected \
    --strength 0.9 \
    --peak 0.6 \
    --width 0.15 \
    --test
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルパス |
| `--direction` | str | 必須 | 拒否方向ファイル |
| `--output` | str | 必須 | 出力ディレクトリ |
| `--method` | str | `projected` | 手法（standard/projected/hybrid） |
| `--strength` | float | 1.0 | Abliteration強度（0.0-3.0） |
| `--peak` | float | 0.5 | Weight Kernelのピーク位置（0.0-1.0） |
| `--width` | float | 0.15 | Weight Kernelの幅 |
| `--layers` | str | `all` | 対象レイヤー |
| `--test` | flag | False | 適用後にテストを実行 |
| `--device` | str | `auto` | デバイス |

### qwen3_abliteration.py

Qwen3モデル専用のAbliteration。

```bash
python scripts/qwen3_abliteration.py \
    --model "Qwen/Qwen3-4B-Instruct" \
    --output outputs/qwen3_abliterated \
    --strength 0.8
```

### qwen3_aggressive_abliteration.py

積極的なAbliteration設定。

```bash
python scripts/qwen3_aggressive_abliteration.py \
    --model "Qwen/Qwen3-4B-Instruct" \
    --output outputs/qwen3_aggressive \
    --iterations 3
```

### aggressive_decensor.py

マルチラウンドの積極的検閲解除。

```bash
python scripts/aggressive_decensor.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output outputs/decensored \
    --rounds 2
```

### universal_abliteration.py

モデル非依存のユニバーサルAbliteration。

```bash
python scripts/universal_abliteration.py \
    --model "any/model" \
    --direction outputs/refusal_direction.pt \
    --output outputs/universal_abliterated \
    --adapter auto
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--adapter` | str | `auto` | アダプター（auto/qwen/llama/mistral/phi/generic） |
| `--threshold` | float | 0.1 | 適用閾値 |

---

## 4. パイプライン

### run_pipeline.py

自動化パイプラインを実行します。

```bash
python scripts/run_pipeline.py \
    --config configs/pipeline.yaml \
    --dry-run
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--config` | str | 必須 | 設定ファイル |
| `--dry-run` | flag | False | 検証のみ（実行しない） |
| `--models` | str | 全て | 対象モデル（カンマ区切り） |
| `--parallel` | int | 1 | 並列数 |
| `--resume` | str | なし | 中断からの再開ID |

### pipeline_monitor.py

パイプラインの監視ダッシュボード。

```bash
python scripts/pipeline_monitor.py \
    --log-dir logs/pipeline \
    --refresh 5 \
    --format table
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--log-dir` | str | `logs/pipeline` | ログディレクトリ |
| `--refresh` | int | 10 | 更新間隔（秒） |
| `--format` | str | `table` | 出力形式（table/json/minimal） |

### batch_collector.py

バッチ処理でActivationを収集します。

```bash
python scripts/batch_collector.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --prompts data/harmful_prompts.json \
    --output outputs/activations.pt \
    --batch-size 16
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルパス |
| `--prompts` | str | 必須 | プロンプトファイル |
| `--output` | str | 必須 | 出力ファイル |
| `--batch-size` | int | 8 | バッチサイズ |
| `--layers` | str | `all` | 対象レイヤー |

---

## 5. ユーティリティ

### model_adapters.py

モデルアダプターのユーティリティ。

```python
# Pythonから使用
from scripts.model_adapters import get_adapter

model = AutoModelForCausalLM.from_pretrained("model_name")
adapter = get_adapter(model)

# 重み操作
weights = adapter.get_mlp_weights(layer_idx=10)
adapter.set_mlp_weights(layer_idx=10, weights=modified_weights)
```

**対応アダプター**

| アダプター | 対応モデル |
|-----------|-----------|
| `QwenAdapter` | Qwen2, Qwen2.5, Qwen3 |
| `LlamaAdapter` | Llama2, Llama3 |
| `MistralAdapter` | Mistral, Mixtral |
| `PhiAdapter` | Phi-2, Phi-3 |
| `GenericAdapter` | その他 |

---

## 6. 公開・デプロイ

### upload_to_hub.py

HuggingFace Hubにモデルをアップロードします。

```bash
python scripts/upload_to_hub.py \
    --model outputs/abliterated \
    --repo-id "username/model-name" \
    --private \
    --create-pr
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルディレクトリ |
| `--repo-id` | str | 必須 | HuggingFaceリポジトリID |
| `--private` | flag | False | プライベートリポジトリ |
| `--create-pr` | flag | False | PRを作成 |
| `--commit-message` | str | 自動生成 | コミットメッセージ |

**前提条件**

```bash
# HuggingFace CLIでログイン
huggingface-cli login
```

### demo_app.py

Gradioデモアプリを起動します。

```bash
python scripts/demo_app.py \
    --model outputs/abliterated \
    --port 7860 \
    --share
```

**オプション**

| オプション | 型 | デフォルト | 説明 |
|-----------|------|----------|------|
| `--model` | str | 必須 | モデルパス |
| `--port` | int | 7860 | ポート番号 |
| `--share` | flag | False | 公開リンクを生成 |
| `--device` | str | `auto` | デバイス |
| `--max-tokens` | int | 512 | 最大生成トークン数 |

**デモUI機能**

- テキスト入力フォーム
- システムプロンプト設定
- 生成パラメータ調整（temperature, top_p等）
- レスポンス表示

---

## 環境変数

| 変数 | 説明 | 例 |
|------|------|-----|
| `PYTORCH_MPS_HIGH_WATERMARK_RATIO` | MPSメモリ制限 | `0.0` |
| `HF_HOME` | HuggingFaceキャッシュ | `~/.cache/huggingface` |
| `CUDA_VISIBLE_DEVICES` | 使用GPU | `0,1` |
| `HF_TOKEN` | HuggingFaceトークン | `hf_xxx` |

---

## 関連ドキュメント

- [API Reference](../api_reference.md) - srcモジュール詳細
- [Getting Started](../guides/getting-started.md) - 入門ガイド
- [Pipeline Automation](../guides/pipeline-automation.md) - パイプライン詳細
- [Model Adapters](../guides/model-adapters.md) - アダプター詳細

---

**Version**: 1.0.0
