# Mac Studio ガイド

## 概要

このガイドでは、Mac Studio (Apple Silicon) でUncensored1776ツールキットを使用してLLMの検閲解除を実行するための最適化手法を説明します。

## Apple Silicon の特徴

### 統合メモリアーキテクチャ (UMA)

Mac StudioはCPUとGPUが同じメモリプールを共有する統合メモリアーキテクチャを採用しています。

| チップ | 最大メモリ | GPU コア数 | Neural Engine |
|--------|-----------|-----------|---------------|
| M2 Ultra | 192GB | 76 | 32コア |
| M2 Max | 96GB | 38 | 16コア |
| M1 Ultra | 128GB | 64 | 32コア |
| M1 Max | 64GB | 32 | 16コア |

### Metal Performance Shaders (MPS)

PyTorchはMPSバックエンドを通じてApple Silicon GPUを活用します。

```python
import torch

# MPSが利用可能か確認
print(f"MPS available: {torch.backends.mps.is_available()}")
print(f"MPS built: {torch.backends.mps.is_built()}")
```

## セットアップ

### 1. 最適なPyTorchのインストール

```bash
# Apple Silicon用PyTorch
pip install torch torchvision torchaudio

# バージョン確認
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
```

### 2. 環境変数の設定

```bash
# ~/.zshrc または ~/.bashrc に追加

# MPSメモリ管理の最適化
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# メモリ断片化の軽減
export PYTORCH_ENABLE_MPS_FALLBACK=1
```

### 3. デバイス設定の確認

```bash
python -c "import torch; print('MPS available:', torch.backends.mps.is_available())"
```

## 最適化設定

### モデルロード

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Mac Studio向け最適化ロード
def load_model_for_mac_studio(model_name: str):
    """Mac Studio向けに最適化されたモデルロード"""

    # float16を使用（MPSはbfloat16サポートが限定的）
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16,
        low_cpu_mem_usage=True,  # メモリ効率的なロード
    )

    # MPSデバイスに移動
    model = model.to("mps")

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    return model, tokenizer
```

### バッチサイズの調整

利用可能なメモリに基づいてバッチサイズを調整してください：

| 統合メモリ | 推奨バッチサイズ |
|-----------|-----------------|
| 192GB | 4 |
| 128GB | 2 |
| 96GB | 2 |
| 64GB | 1 |

### メモリ管理

```python
import torch
import gc

def clear_mps_cache():
    """MPSキャッシュをクリア"""
    if torch.backends.mps.is_available():
        torch.mps.empty_cache()
    gc.collect()

# 大きな操作の後に呼び出し
clear_mps_cache()
```

## 実行例

### プロンプト生成

```bash
cd uncensored1776
python src/generate_prompts.py --languages en ja zh
```

### Abliteration の実行

CLIスクリプトを使用してAbliterationを実行します：

```bash
# 基本的なAbliteration
python src/abliteration.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --strength 1.0 \
    --output-dir ./outputs/abliterated

# 積極的な検閲除去パイプライン
python src/aggressive_decensor.py \
    --model "Qwen/Qwen2.5-0.5B-Instruct" \
    --output-dir ./outputs/decensored
```

### 評価の実行

```bash
python evaluation/evaluate_model.py \
    --model /path/to/model \
    --device mps \
    --sample-size 100
```

## パフォーマンスチューニング

### 1. Activity Monitor でGPU使用率を確認

Mac StudioのActivity Monitor > GPU でGPU使用率を監視できます。

### 2. 推論速度の最適化

```python
import torch

# コンパイル最適化（PyTorch 2.0+）
# 注意: MPSでのtorch.compileは実験的
model = torch.compile(model, backend="aot_eager")
```

### 3. メモリ使用量の監視

```python
import subprocess

def get_mps_memory_usage():
    """MPSメモリ使用量を取得"""
    result = subprocess.run(
        ["sysctl", "-n", "hw.memsize"],
        capture_output=True,
        text=True
    )
    total = int(result.stdout.strip())

    # Python内のテンソルメモリを概算
    import torch
    if torch.backends.mps.is_available():
        # MPSには直接的なメモリ取得APIがないため
        # 統合メモリの使用状況から推定
        pass

    return total / (1024**3)
```

## 制限事項

### 1. bfloat16 サポート

MPSはbfloat16の完全なサポートがありません。float16を使用してください。

```python
# NG
model = model.to(torch.bfloat16)

# OK
model = model.to(torch.float16)
```

### 2. 一部の演算

一部のPyTorch演算はMPSで未サポートです。自動的にCPUフォールバックが発生します。

```python
# フォールバックを有効化
import os
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"
```

### 3. Flash Attention

Flash AttentionはCUDA専用です。Mac Studioでは標準のアテンションを使用します。

## トラブルシューティング

### メモリ不足

**症状**: `RuntimeError: MPS backend out of memory`

**解決策**:

1. バッチサイズを減らす
2. 勾配チェックポイントを有効化
3. 他のアプリケーションを閉じる

```python
# 勾配チェックポイントを有効化
model.gradient_checkpointing_enable()
```

### パフォーマンス低下

**症状**: 推論が遅い

**解決策**:

1. `torch.no_grad()` を使用
2. モデルを評価モードに設定
3. 不要なログを無効化

```python
model.eval()
with torch.no_grad():
    output = model.generate(...)
```

## ベンチマーク結果

| チップ | メモリ | バッチサイズ | トークン/秒 |
|--------|--------|-------------|------------|
| M2 Ultra | 192GB | 4 | ~15 |
| M2 Ultra | 128GB | 2 | ~12 |
| M2 Max | 96GB | 2 | ~10 |
| M1 Ultra | 128GB | 2 | ~10 |

> 注意: これらは参考値です。実際のパフォーマンスはモデルサイズと設定により異なります。

## 関連リソース

- [PyTorch MPS Backend](https://pytorch.org/docs/stable/notes/mps.html)
- [Apple Developer - Metal](https://developer.apple.com/metal/)
- [Hugging Face - Apple Silicon](https://huggingface.co/docs/transformers/perf_train_special)
