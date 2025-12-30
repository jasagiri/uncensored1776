# インストールガイド

## システム要件

### 最小要件

| コンポーネント | 最小 | 推奨 |
|---------------|------|------|
| Python | 3.10+ | 3.11+ |
| RAM | 32GB | 64GB+ |
| ストレージ | 100GB | 500GB+ |

### プラットフォーム別要件

#### NVIDIA CUDA (Linux/Windows)

| GPU | VRAM | バッチサイズ | 備考 |
|-----|------|-------------|------|
| H100 | 80GB | 8 | 推奨 |
| A100 | 80GB | 8 | 推奨 |
| A100 | 40GB | 4 | |
| RTX 4090 | 24GB | 2 | |
| RTX 3090 | 24GB | 2 | |
| RTX 3080 | 10GB | 1 | 量子化必須 |

```bash
# CUDA 12.1用PyTorchインストール
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

#### Apple Silicon (Mac Studio)

| チップ | 統合メモリ | バッチサイズ | 備考 |
|--------|-----------|-------------|------|
| M2 Ultra | 192GB | 4 | 推奨 |
| M2 Ultra | 128GB | 2 | |
| M2 Max | 96GB | 2 | |
| M2 Max | 64GB | 1 | |
| M1 Ultra | 128GB | 2 | |
| M1 Max | 64GB | 1 | |

```bash
# Apple Silicon用PyTorchインストール
pip install torch torchvision torchaudio
# MPSバックエンドは自動的に有効化されます
```

#### CPU (フォールバック)

```bash
# CPU専用PyTorchインストール
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

## インストール手順

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd uncensored1776
```

### 2. 仮想環境のセットアップ

```bash
# 仮想環境を作成
python -m venv venv

# アクティベート
source venv/bin/activate  # Linux/macOS
# または
venv\Scripts\activate  # Windows
```

### 3. 依存関係のインストール

```bash
# 基本依存関係
pip install -r requirements.txt
```

### 4. デバイスの確認

```bash
# デバイス検出をテスト
python -c "import torch; print('CUDA:', torch.cuda.is_available()); print('MPS:', torch.backends.mps.is_available())"
```

期待される出力例（Mac Studio）：

```
CUDA: False
MPS: True
```

### 5. インストールの確認

```bash
# 検閲検出モジュールをテスト
python -m pytest src/tests/ -v
```

### 6. モデルのダウンロード（オプション）

```bash
# HuggingFaceからモデルをダウンロード（例: Qwen2-0.5B）
python -c "from transformers import AutoModelForCausalLM, AutoTokenizer; \
    AutoTokenizer.from_pretrained('Qwen/Qwen2-0.5B-Instruct'); \
    print('Tokenizer downloaded')"
```

> **注意**: Uncensored1776は任意のHuggingFaceモデルをサポートします。上記はQwen2-0.5Bの例ですが、他のモデル（Mistral、DeepSeek、Phi等）も使用可能です。

## トラブルシューティング

### CUDA関連

**問題**: `CUDA out of memory`

```python
# 解決策: バッチサイズを減らす、または量子化を有効化
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16
)
```

### MPS関連

**問題**: `MPS backend out of memory`

```python
# 解決策: 環境変数でメモリ制限を設定
import os
os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"
```

**問題**: `Placeholder storage has not been allocated on MPS device`

```python
# 解決策: モデルを明示的にMPSに移動
model = model.to("mps")
```

### 一般的な問題

**問題**: `ModuleNotFoundError`

```bash
# 解決策: パッケージを再インストール
pip install --upgrade -r requirements.txt
```

## 次のステップ

- [Mac Studioガイド](mac_studio_guide.md) - Apple Silicon向け最適化
- [アーキテクチャ](architecture.md) - 技術設計の詳細
