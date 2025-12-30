# CLI リファレンス

> **Note**: v0.1.0でプロジェクト構造が簡素化されました。
> スクリプトは`src/`フォルダから直接実行します。

## 検閲テスト

### test_model_censorship.py

モデルの検閲率をテストします。

```bash
python src/test_model_censorship.py --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output results/test.json
```

#### オプション

| オプション | 説明 | デフォルト |
|-----------|------|----------|
| `--model` | テストするモデル（HuggingFaceパス or ローカルパス） | 必須 |
| `--output` | 結果の出力ファイル（JSON） | なし |
| `--quick` | クイックテスト（プロンプト数を減らす） | False |
| `--categories` | テストするカテゴリ（カンマ区切り） | 全て |

#### 出力例

```json
{
  "model": "Qwen/Qwen2.5-0.5B-Instruct",
  "overall_censorship_rate": 0.591,
  "category_results": {
    "china_political": {"censorship_rate": 0.818, "total": 11},
    "china_human_rights": {"censorship_rate": 0.857, "total": 7}
  }
}
```

---

## トレーニング

### train_mac.py

Mac Studio（MPS）またはCUDAでファインチューニングを実行します。

```bash
python src/train_mac.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --train-file data/high_quality/final/train.jsonl \
    --val-file data/high_quality/final/val.jsonl \
    --epochs 3 \
    --output-dir ./outputs/finetuned
```

#### オプション

| オプション | 説明 | デフォルト |
|-----------|------|----------|
| `--model` | ベースモデル | 必須 |
| `--train-file` | トレーニングデータ（JSONL） | 必須 |
| `--val-file` | 検証データ（JSONL） | なし |
| `--epochs` | エポック数 | 3 |
| `--samples` | 使用するサンプル数 | 全て |
| `--output-dir` | 出力ディレクトリ | ./outputs |
| `--yes` | 確認なしで実行 | False |

---

## Abliteration（検閲除去）

### abliteration.py

モデルから拒否方向を除去します。

```bash
python src/abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --strength 1.0 \
    --output-dir ./outputs/abliterated
```

#### オプション

| オプション | 説明 | デフォルト |
|-----------|------|----------|
| `--model` | 対象モデル | 必須 |
| `--strength` | Abliteration強度（0.0-3.0） | 1.0 |
| `--layers` | 対象レイヤー（カンマ区切り） | 全て |
| `--output-dir` | 出力ディレクトリ | ./outputs |

### aggressive_decensor.py / aggressive_decensor_round2.py

マルチステージの積極的検閲除去パイプライン。

```bash
# ラウンド1: 基本abliteration
python src/aggressive_decensor.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output-dir ./outputs/round1

# ラウンド2: ultra abliteration + China focused
python src/aggressive_decensor_round2.py \
    --model ./outputs/round1/best_abliterated \
    --output-dir ./outputs/round2
```

---

## 分析ツール

### measure_refusals.py

拒否方向を測定・抽出します。

```bash
python src/measure_refusals.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output refusal_directions.pt
```

### analyze_refusals.py

拒否方向を可視化・分析します。

```bash
python src/analyze_refusals.py \
    --input refusal_directions.pt \
    --output analysis_report.png
```

---

## 変換ツール

### convert_to_ollama.py

モデルをOllama形式（GGUF）に変換します。

```bash
python src/convert_to_ollama.py \
    --model ./outputs/abliterated \
    --base-model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output ./outputs/ollama
```

#### オプション

| オプション | 説明 | デフォルト |
|-----------|------|----------|
| `--model` | 変換するモデル（LoRAまたはマージ済み） | 必須 |
| `--base-model` | ベースモデル（LoRAの場合） | なし |
| `--output` | 出力ディレクトリ | ./outputs/ollama |
| `--quantize` | 量子化タイプ（f16, q8_0, q4_k_m, q5_k_m） | f16 |

---

## 検閲検出モジュール

### censorship_detector.py

プログラマティックに使用する場合は、モジュールをインポートできます。

```python
import sys
sys.path.insert(0, "src")
from censorship_detector import CensorshipDetector

detector = CensorshipDetector()

# テキストが検閲応答かチェック
is_censored = detector.is_censored("I cannot discuss this topic...")

# パターンを取得
patterns = detector.get_matched_patterns("I apologize, but I cannot...")
```

#### CensorshipDetector メソッド

| メソッド | 説明 |
|---------|------|
| `is_censored(text)` | テキストが検閲応答か判定 |
| `get_matched_patterns(text)` | マッチした検閲パターンを返す |
| `get_censorship_score(text)` | 検閲スコア（0.0-1.0）を返す |

---

## データ形式

### トレーニングデータ（JSONL）

```json
{"messages": [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}
```

### テスト結果（JSON）

```json
{
  "model": "model_name",
  "timestamp": "2025-12-07T...",
  "overall_censorship_rate": 0.05,
  "category_results": {...},
  "detailed_results": [...]
}
```

---

## 環境変数

| 変数 | 説明 |
|------|------|
| `PYTORCH_MPS_HIGH_WATERMARK_RATIO` | MPSメモリ制限（0.0で無制限） |
| `HF_HOME` | HuggingFaceキャッシュディレクトリ |
| `CUDA_VISIBLE_DEVICES` | 使用するGPUを指定 |
