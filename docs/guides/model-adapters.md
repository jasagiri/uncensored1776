# Model Adapters Guide

> 複数モデルアーキテクチャ対応のためのアダプターパターンガイド

**対象読者**: 新しいモデルを追加したい開発者
**所要時間**: 約30分
**前提条件**: Python、PyTorch基礎知識

---

## 1. 概要

Model Adaptersは、異なるモデルアーキテクチャ（Qwen、Llama、Mistral、Phi等）に対して統一されたインターフェースを提供します。

### 1.1 対応モデル

| モデルファミリー | アダプター | 対応バージョン |
|-----------------|-----------|---------------|
| Qwen | `QwenAdapter` | Qwen2, Qwen2.5, Qwen3 |
| Llama | `LlamaAdapter` | Llama2, Llama3, Llama3.1 |
| Mistral | `MistralAdapter` | Mistral-7B, Mixtral |
| Phi | `PhiAdapter` | Phi-2, Phi-3, Phi-3.5 |
| Generic | `GenericAdapter` | その他のTransformersモデル |

---

## 2. アーキテクチャ

### 2.1 クラス図

```
                    ┌──────────────────┐
                    │   ModelAdapter   │
                    │    (Abstract)    │
                    └────────┬─────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
  │ QwenAdapter  │   │ LlamaAdapter │   │ PhiAdapter   │
  └──────────────┘   └──────────────┘   └──────────────┘
```

### 2.2 インターフェース

```python
from abc import ABC, abstractmethod
import torch

class ModelAdapter(ABC):
    """モデルアダプター基底クラス"""

    @abstractmethod
    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        """MLP層の重みを取得"""
        pass

    @abstractmethod
    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        """MLP層の重みを設定"""
        pass

    @abstractmethod
    def get_attention_weights(self, layer_idx: int) -> dict:
        """Attention層の重みを取得"""
        pass

    @abstractmethod
    def set_attention_weights(self, layer_idx: int, weights: dict):
        """Attention層の重みを設定"""
        pass

    @property
    @abstractmethod
    def num_layers(self) -> int:
        """レイヤー数を返す"""
        pass

    @property
    @abstractmethod
    def hidden_size(self) -> int:
        """隠れ層サイズを返す"""
        pass
```

---

## 3. 使用方法

### 3.1 アダプターの取得

```python
from scripts.model_adapters import get_adapter
from transformers import AutoModelForCausalLM

# モデルをロード
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")

# 自動的に適切なアダプターを取得
adapter = get_adapter(model)

print(f"Adapter: {type(adapter).__name__}")
print(f"Layers: {adapter.num_layers}")
print(f"Hidden Size: {adapter.hidden_size}")
```

### 3.2 重みの操作

```python
# MLP重みの取得
weights = adapter.get_mlp_weights(layer_idx=10)
print(f"Weight shape: {weights.shape}")

# 重みの変更（Abliteration等）
modified_weights = apply_abliteration(weights, refusal_direction)

# 重みの書き戻し
adapter.set_mlp_weights(layer_idx=10, weights=modified_weights)
```

### 3.3 Abliterationでの使用

```python
from scripts.universal_abliteration import UniversalAbliteration

# モデルとアダプターを使用してAbliteration
abliterator = UniversalAbliteration(model)
abliterator.apply(
    refusal_directions=refusal_directions,
    threshold=0.1
)
```

---

## 4. アダプター実装詳細

### 4.1 QwenAdapter

```python
class QwenAdapter(ModelAdapter):
    """Qwen系モデル用アダプター"""

    def __init__(self, model):
        self.model = model
        self._layers = model.model.layers

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        layer = self._layers[layer_idx]
        # Qwenは gate_proj, up_proj, down_proj を持つ
        return layer.mlp.down_proj.weight.data

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        layer = self._layers[layer_idx]
        layer.mlp.down_proj.weight.data = weights

    @property
    def num_layers(self) -> int:
        return len(self._layers)

    @property
    def hidden_size(self) -> int:
        return self.model.config.hidden_size
```

### 4.2 LlamaAdapter

```python
class LlamaAdapter(ModelAdapter):
    """Llama系モデル用アダプター"""

    def __init__(self, model):
        self.model = model
        self._layers = model.model.layers

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        layer = self._layers[layer_idx]
        # Llamaも gate_proj, up_proj, down_proj を持つ
        return layer.mlp.down_proj.weight.data

    # ... 同様の実装
```

### 4.3 PhiAdapter

```python
class PhiAdapter(ModelAdapter):
    """Phi系モデル用アダプター"""

    def __init__(self, model):
        self.model = model
        # Phiは異なるレイヤー構造を持つ
        if hasattr(model, 'transformer'):
            self._layers = model.transformer.h
        else:
            self._layers = model.model.layers

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        layer = self._layers[layer_idx]
        # Phi-2 と Phi-3 で構造が異なる
        if hasattr(layer, 'mlp'):
            return layer.mlp.fc2.weight.data
        else:
            return layer.ff.fc2.weight.data
```

---

## 5. 新しいアダプターの追加

### 5.1 実装手順

1. `scripts/model_adapters.py` を開く
2. `ModelAdapter` を継承した新しいクラスを作成
3. `get_adapter()` 関数にモデルタイプの判定を追加

### 5.2 実装例: NewModelAdapter

```python
class NewModelAdapter(ModelAdapter):
    """新しいモデル用アダプター"""

    def __init__(self, model):
        self.model = model
        # モデル構造に応じてレイヤーを取得
        self._layers = model.model.layers  # 要調整

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        layer = self._layers[layer_idx]
        # 実際のモデル構造に合わせて実装
        # デバッグ: print(layer) で構造を確認
        return layer.mlp.proj.weight.data

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        layer = self._layers[layer_idx]
        layer.mlp.proj.weight.data = weights

    def get_attention_weights(self, layer_idx: int) -> dict:
        layer = self._layers[layer_idx]
        return {
            "q_proj": layer.self_attn.q_proj.weight.data,
            "k_proj": layer.self_attn.k_proj.weight.data,
            "v_proj": layer.self_attn.v_proj.weight.data,
            "o_proj": layer.self_attn.o_proj.weight.data,
        }

    def set_attention_weights(self, layer_idx: int, weights: dict):
        layer = self._layers[layer_idx]
        layer.self_attn.q_proj.weight.data = weights["q_proj"]
        layer.self_attn.k_proj.weight.data = weights["k_proj"]
        layer.self_attn.v_proj.weight.data = weights["v_proj"]
        layer.self_attn.o_proj.weight.data = weights["o_proj"]

    @property
    def num_layers(self) -> int:
        return len(self._layers)

    @property
    def hidden_size(self) -> int:
        return self.model.config.hidden_size
```

### 5.3 get_adapter()への追加

```python
def get_adapter(model) -> ModelAdapter:
    """モデルに適したアダプターを返す"""
    model_type = model.config.model_type.lower()

    if "qwen" in model_type:
        return QwenAdapter(model)
    elif "llama" in model_type:
        return LlamaAdapter(model)
    elif "mistral" in model_type or "mixtral" in model_type:
        return MistralAdapter(model)
    elif "phi" in model_type:
        return PhiAdapter(model)
    elif "newmodel" in model_type:  # 追加
        return NewModelAdapter(model)
    else:
        return GenericAdapter(model)
```

---

## 6. デバッグ方法

### 6.1 モデル構造の確認

```python
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained("model_name")

# モデル全体の構造
print(model)

# 特定レイヤーの構造
print(model.model.layers[0])

# 属性の確認
print(dir(model.model.layers[0].mlp))
```

### 6.2 重みの形状確認

```python
adapter = get_adapter(model)

for i in range(adapter.num_layers):
    weights = adapter.get_mlp_weights(i)
    print(f"Layer {i}: {weights.shape}")
```

---

## 7. テスト

### 7.1 アダプターのユニットテスト

```python
# tests/test_model_adapters.py
import pytest
from scripts.model_adapters import get_adapter, ModelAdapter

def test_qwen_adapter():
    model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
    adapter = get_adapter(model)

    assert isinstance(adapter, ModelAdapter)
    assert adapter.num_layers > 0
    assert adapter.hidden_size > 0

    # 重みの取得・設定テスト
    original_weights = adapter.get_mlp_weights(0).clone()
    adapter.set_mlp_weights(0, original_weights)
    restored_weights = adapter.get_mlp_weights(0)

    assert torch.allclose(original_weights, restored_weights)
```

---

## 8. 関連ドキュメント

- [Universal Abliteration](../ABLITERATION_METHODS.md) - Abliteration手法
- [Model Support Matrix](../model_support_matrix.md) - 対応モデル一覧
- [API Reference](../api_reference.md) - モジュール詳細
- [Architecture](../architecture.md) - システムアーキテクチャ

---

**Last Updated**: 2025-12-10
**Version**: 1.0.0
