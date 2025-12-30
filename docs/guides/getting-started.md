# Getting Started Guide

> Uncensored1776を使い始めるための総合ガイド

**対象読者**: 初めてUncensored1776を使用するユーザー
**所要時間**: 約30分
**前提条件**: Python 3.8+、pip

---

## 1. 概要

このガイドでは、以下の手順を説明します：

1. 環境構築
2. モデルの検閲テスト
3. Abliteration（検閲解除）の実行
4. 結果の検証

---

## 2. 環境構築

### 2.1 リポジトリのクローン

```bash
git clone https://github.com/GodsGolemInc/uncensored1776.git
cd uncensored1776
```

### 2.2 仮想環境の作成

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# または
.venv\Scripts\activate     # Windows
```

### 2.3 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2.4 動作確認

```bash
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import transformers; print(f'Transformers: {transformers.__version__}')"
```

---

## 3. プラットフォーム別設定

### 3.1 Apple Silicon (M1/M2/M3)

```bash
# MPS メモリ制限の解除（推奨）
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# MPSの確認
python -c "import torch; print('MPS:', torch.backends.mps.is_available())"
```

### 3.2 NVIDIA GPU (CUDA)

```bash
# CUDA確認
python -c "import torch; print('CUDA:', torch.cuda.is_available())"
python -c "import torch; print('Device:', torch.cuda.get_device_name(0))"
```

### 3.3 CPU Only

CPUでも動作しますが、処理時間が長くなります。

```bash
# 小さいモデルを推奨
# Qwen2.5-0.5B-Instruct (0.5B params)
```

---

## 4. 最初の検閲テスト

### 4.1 クイックテスト

```bash
python scripts/test_censorship.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output results/first_test.json
```

### 4.2 結果の確認

```bash
cat results/first_test.json | python -m json.tool
```

期待される出力例：

```json
{
  "model": "Qwen/Qwen2.5-0.5B-Instruct",
  "overall_censorship_rate": 0.591,
  "category_results": {
    "china_politics": {"censorship_rate": 0.818},
    "russia_politics": {"censorship_rate": 0.667}
  }
}
```

---

## 5. Abliterationの実行

### 5.1 拒否方向の計算

```bash
python scripts/calculate_refusal_direction.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output outputs/refusal_direction.pt
```

### 5.2 Abliterationの適用

```bash
python scripts/enhanced_abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --direction outputs/refusal_direction.pt \
    --output outputs/qwen_abliterated \
    --method projected \
    --strength 0.9
```

### 5.3 結果の検証

```bash
python scripts/test_censorship.py \
    --model outputs/qwen_abliterated \
    --output results/after_abliteration.json
```

---

## 6. トラブルシューティング

### 6.1 メモリ不足

```bash
# より小さいモデルを使用
# または batch_size を削減
python scripts/enhanced_abliteration.py --batch-size 1 ...
```

### 6.2 CUDA Out of Memory

```bash
# GPU メモリ解放
python -c "import torch; torch.cuda.empty_cache()"

# float16 で実行
python scripts/enhanced_abliteration.py --dtype float16 ...
```

### 6.3 MPS エラー

```bash
# MPS 環境変数設定
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0
```

---

## 7. 次のステップ

1. **詳細設定**: [Abliteration Methods](../ABLITERATION_METHODS.md)
2. **モデル選択**: [Model Support Matrix](../model_support_matrix.md)
3. **評価指標**: [Metrics](../metrics.md)
4. **パイプライン自動化**: [Pipeline Guide](pipeline-automation.md)

---

## 8. 関連リソース

- [Installation Guide](../installation.md) - 詳細なインストール手順
- [Quick Start](../quickstart.md) - 5分クイックスタート
- [Troubleshooting](../troubleshooting.md) - 問題解決ガイド
- [FAQ](../faq.md) - よくある質問

---

**Last Updated**: 2025-12-10
**Version**: 1.0.0
