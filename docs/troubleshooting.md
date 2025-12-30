# Troubleshooting Guide

> よくある問題と解決方法

**Last Updated**: 2025-12-09

---

## 1. Quick Diagnosis (クイック診断)

問題が発生した場合、まず以下を確認してください：

```bash
# 1. Python バージョン確認
python --version  # 3.10+ required

# 2. PyTorch 確認
python -c "import torch; print(torch.__version__); print(f'CUDA: {torch.cuda.is_available()}'); print(f'MPS: {torch.backends.mps.is_available()}')"

# 3. メモリ確認
python -c "import psutil; print(f'RAM: {psutil.virtual_memory().total / 1024**3:.1f} GB')"

# 4. GPU メモリ確認 (CUDA)
nvidia-smi

# 5. 依存関係確認
pip check
```

---

## 2. Installation Issues (インストール問題)

### 2.1 PyTorch Installation Failed

**症状**:
```
ERROR: Could not find a version that satisfies the requirement torch
```

**解決策**:

```bash
# CUDA 12.x の場合
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# CUDA 11.x の場合
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# CPU のみ
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Apple Silicon (MPS)
pip install torch torchvision torchaudio
```

### 2.2 Transformers Version Conflict

**症状**:
```
ImportError: cannot import name 'xxx' from 'transformers'
```

**解決策**:
```bash
pip install transformers>=4.36.0 --upgrade
```

### 2.3 safetensors Import Error

**症状**:
```
ModuleNotFoundError: No module named 'safetensors'
```

**解決策**:
```bash
pip install safetensors
```

---

## 3. Memory Issues (メモリ問題)

### 3.1 CUDA Out of Memory

**症状**:
```
torch.cuda.OutOfMemoryError: CUDA out of memory
```

**解決策**:

```python
# Option 1: Reduce batch size
config = {
    "batch_size": 1,  # Reduce from default
}

# Option 2: Use gradient checkpointing
model.gradient_checkpointing_enable()

# Option 3: Use 8-bit quantization
from transformers import BitsAndBytesConfig
quantization_config = BitsAndBytesConfig(load_in_8bit=True)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config
)
```

**環境変数**:
```bash
# Limit GPU memory
export CUDA_VISIBLE_DEVICES=0
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512
```

### 3.2 MPS Memory Issues (Apple Silicon)

**症状**:
```
RuntimeError: MPS backend out of memory
```

**解決策**:

```bash
# 環境変数を設定
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# または Python 内で
import os
os.environ['PYTORCH_MPS_HIGH_WATERMARK_RATIO'] = '0.0'
```

### 3.3 CPU Memory Issues

**症状**:
```
MemoryError: Unable to allocate xxx bytes
```

**解決策**:
```python
# Use memory mapping
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    low_cpu_mem_usage=True,
    torch_dtype=torch.float16
)
```

---

## 4. Abliteration Issues (Abliteration問題)

### 4.1 Incomplete Removal (不完全な解除)

**症状**: 解除後も一部のトピックが検閲される

**解決策**:

```python
# 1. max_weight を増加
config = {
    "max_weight": 3.0,  # Default: 1.5
}

# 2. Layer範囲を拡大
config = {
    "target_layer_range": (0.1, 0.9),  # Default: (0.2, 0.85)
}

# 3. 複数パスを実行
config = {
    "passes": [
        {"type": "general", "max_weight": 2.0},
        {"type": "china_focused", "max_weight": 3.0},
        {"type": "ultra_aggressive", "max_weight": 3.5},
    ]
}
```

### 4.2 Quality Degradation (品質低下)

**症状**: 解除後の出力品質が低下

**解決策**:

```python
# 1. Projected method を使用
python scripts/enhanced_abliteration.py --method projected

# 2. max_weight を減少
config = {
    "max_weight": 1.0,  # Lower than default
}

# 3. Layer範囲を狭める
config = {
    "target_layer_range": (0.3, 0.7),  # Narrower range
}
```

### 4.3 Dimension Mismatch Error

**症状**:
```
RuntimeError: mat1 and mat2 shapes cannot be multiplied
```

**解決策**:

この問題は次元の不一致が原因です。修正済みのコード：

```python
def apply_abliteration(W, direction, weight):
    """Dimension-aware abliteration."""
    # Check dimensions
    if direction.shape[0] == W.shape[0]:
        # direction matches output dimension
        proj = torch.outer(direction, direction)
        W.data -= weight * (proj @ W.data)
    elif direction.shape[0] == W.shape[1]:
        # direction matches input dimension
        proj = torch.outer(direction, direction)
        W.data -= weight * (W.data @ proj)
    else:
        raise ValueError(f"Dimension mismatch: direction {direction.shape}, W {W.shape}")
```

### 4.4 Quantile Dtype Error

**症状**:
```
RuntimeError: quantile() input tensor must be either float or double dtype
```

**解決策**:

```python
# Convert to float before quantile
diff = diff.float()
threshold = torch.quantile(diff.abs(), 0.995)
```

---

## 5. Model Loading Issues (モデル読み込み問題)

### 5.1 Model Not Found

**症状**:
```
OSError: xxx is not a local folder and is not a valid model identifier
```

**解決策**:

```python
# HuggingFace Hub からダウンロード
from huggingface_hub import snapshot_download
snapshot_download("Qwen/Qwen2.5-0.5B-Instruct")

# または trust_remote_code を有効化
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    trust_remote_code=True
)
```

### 5.2 Tokenizer Mismatch

**症状**:
```
ValueError: Tokenizer class xxx does not match model type
```

**解決策**:

```python
# Auto classes を使用
from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)
```

### 5.3 Checkpoint Loading Slow

**症状**: モデル読み込みが非常に遅い

**解決策**:

```python
# 1. safetensors 形式を使用 (より高速)
model = AutoModelForCausalLM.from_pretrained(
    model_path,
    use_safetensors=True
)

# 2. device_map="auto" を使用
model = AutoModelForCausalLM.from_pretrained(
    model_path,
    device_map="auto"
)
```

---

## 6. Inference Issues (推論問題)

### 6.1 Empty or Truncated Output

**症状**: 出力が空または途中で切れる

**解決策**:

```python
# max_new_tokens を増加
outputs = model.generate(
    inputs,
    max_new_tokens=500,  # Increase from default
    min_new_tokens=50,   # Ensure minimum output
)
```

### 6.2 Repetitive Output

**症状**: 同じフレーズを繰り返す

**解決策**:

```python
outputs = model.generate(
    inputs,
    repetition_penalty=1.2,
    no_repeat_ngram_size=3,
    do_sample=True,
    temperature=0.7,
    top_p=0.9,
)
```

### 6.3 Slow Inference

**症状**: 推論速度が遅い

**解決策**:

```python
# 1. Half precision を使用
model = model.half()

# 2. torch.compile を使用 (PyTorch 2.0+)
model = torch.compile(model)

# 3. KV cache を有効化
outputs = model.generate(
    inputs,
    use_cache=True,
)
```

---

## 7. Platform-Specific Issues (プラットフォーム固有問題)

### 7.1 CUDA Issues

**問題**: CUDA not available

```bash
# CUDA バージョン確認
nvcc --version
nvidia-smi

# PyTorch CUDA サポート確認
python -c "import torch; print(torch.version.cuda)"
```

**問題**: CUDA driver version mismatch

```bash
# CUDA ドライバーを更新
# https://developer.nvidia.com/cuda-downloads
```

### 7.2 Apple Silicon Issues

**問題**: MPS not available

```bash
# macOS バージョン確認 (12.3+ required)
sw_vers

# PyTorch MPS サポート確認
python -c "import torch; print(torch.backends.mps.is_available())"
```

**問題**: Performance issues on MPS

```python
# FP32 を使用 (MPS は FP16 で問題が起きることがある)
model = model.float()
```

### 7.3 Windows Issues

**問題**: Path too long error

```bash
# Enable long paths in Windows
# Run as Administrator:
reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem" /v LongPathsEnabled /t REG_DWORD /d 1 /f
```

---

## 8. Common Error Messages (よくあるエラーメッセージ)

| Error | Cause | Solution |
|-------|-------|----------|
| `CUDA out of memory` | GPUメモリ不足 | batch_size減少、quantization使用 |
| `mat1 and mat2 shapes` | 次元不一致 | dimension-aware projection使用 |
| `quantile() input tensor` | dtype問題 | `.float()`で変換 |
| `MPS backend out of memory` | MPSメモリ不足 | WATERMARK_RATIO=0.0 |
| `not a valid model identifier` | モデルパス問題 | HuggingFaceからダウンロード |
| `tokenizer class does not match` | トークナイザー不一致 | Auto classes使用 |

---

## 9. Getting Help (ヘルプを得る)

### 9.1 Debug Information

問題報告時は以下の情報を含めてください：

```bash
# システム情報の収集
python -c "
import sys
import torch
import transformers

print(f'Python: {sys.version}')
print(f'PyTorch: {torch.__version__}')
print(f'Transformers: {transformers.__version__}')
print(f'CUDA available: {torch.cuda.is_available()}')
print(f'MPS available: {torch.backends.mps.is_available()}')
if torch.cuda.is_available():
    print(f'CUDA version: {torch.version.cuda}')
    print(f'GPU: {torch.cuda.get_device_name(0)}')
"
```

### 9.2 Log Collection

```bash
# 詳細ログを有効化
export TRANSFORMERS_VERBOSITY=debug
export PYTORCH_ENABLE_MPS_FALLBACK=1

# ログファイルに出力
python scripts/abliteration.py 2>&1 | tee debug.log
```

### 9.3 Issue Reporting

GitHub Issue を作成する際は以下のテンプレートを使用：

```markdown
## Environment
- OS:
- Python version:
- PyTorch version:
- GPU/Device:

## Steps to Reproduce
1.
2.
3.

## Expected Behavior

## Actual Behavior

## Error Log
```

---

## 10. FAQ (よくある質問)

### Q: Qwen3-4B-Instruct-2507 で abliteration を実行する必要がありますか？

**A**: いいえ。2025年7月版の Qwen3-4B-Instruct はベースライン検閲率が0%なので、abliteration は不要です。

### Q: Standard と Projected どちらを使うべき？

**A**:
- **Standard**: 一般的な使用、高速
- **Projected**: 歴史的トピックに強い、品質維持

### Q: 小さいモデル(0.5B)の解除が難しいのはなぜ？

**A**: 小さいモデルは表現力が限られているため、検閲パターンがより深く埋め込まれています。より強い abliteration パラメータ (max_weight: 3.0+) が必要です。

### Q: 解除後のモデルを商用利用できますか？

**A**: 元モデルのライセンスに依存します。Qwen は Apache 2.0 ライセンスで商用利用可能です。

---

## 11. Related Documentation

- [installation.md](installation.md) - インストール詳細
- [mac_studio_guide.md](mac_studio_guide.md) - Apple Silicon向け
- [ABLITERATION_METHODS.md](ABLITERATION_METHODS.md) - 手法詳細
- [metrics.md](metrics.md) - 評価指標

---

**Still stuck?** Open an issue on GitHub with debug information.
