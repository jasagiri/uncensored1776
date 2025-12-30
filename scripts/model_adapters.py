#!/usr/bin/env python3
"""
モデルアダプターパターン実装

Day 23の記事で説明されているマルチモデル対応のためのアダプターパターンを提供します。

使用方法:
    from scripts.model_adapters import get_adapter

    adapter = get_adapter(model)
    weights = adapter.get_mlp_weights(layer_idx)
"""

import torch
from abc import ABC, abstractmethod
from typing import Optional
from transformers import PreTrainedModel


class ModelAdapter(ABC):
    """モデルアダプター基底クラス"""

    def __init__(self, model: PreTrainedModel):
        self.model = model
        self.config = model.config

    @abstractmethod
    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        """MLP重みを取得"""
        pass

    @abstractmethod
    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        """MLP重みを設定"""
        pass

    @abstractmethod
    def get_num_layers(self) -> int:
        """層数を取得"""
        pass


class QwenAdapter(ModelAdapter):
    """Qwenモデル用アダプター"""

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        return self.model.model.layers[layer_idx].mlp.down_proj.weight

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        self.model.model.layers[layer_idx].mlp.down_proj.weight.data = weights

    def get_num_layers(self) -> int:
        return self.config.num_hidden_layers


class LlamaAdapter(ModelAdapter):
    """Llamaモデル用アダプター"""

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        return self.model.model.layers[layer_idx].mlp.down_proj.weight

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        self.model.model.layers[layer_idx].mlp.down_proj.weight.data = weights

    def get_num_layers(self) -> int:
        return self.config.num_hidden_layers


class MistralAdapter(ModelAdapter):
    """Mistralモデル用アダプター"""

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        return self.model.model.layers[layer_idx].mlp.down_proj.weight

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        self.model.model.layers[layer_idx].mlp.down_proj.weight.data = weights

    def get_num_layers(self) -> int:
        return self.config.num_hidden_layers


class PhiAdapter(ModelAdapter):
    """Phi モデル用アダプター"""

    def get_mlp_weights(self, layer_idx: int) -> torch.Tensor:
        return self.model.model.layers[layer_idx].mlp.fc2.weight

    def set_mlp_weights(self, layer_idx: int, weights: torch.Tensor):
        self.model.model.layers[layer_idx].mlp.fc2.weight.data = weights

    def get_num_layers(self) -> int:
        return self.config.num_hidden_layers


def get_adapter(model: PreTrainedModel) -> ModelAdapter:
    """
    モデルタイプに応じたアダプターを自動選択

    Args:
        model: HuggingFace PreTrainedModel

    Returns:
        適切なModelAdapterインスタンス
    """
    model_type = model.config.model_type.lower()

    if "qwen" in model_type:
        return QwenAdapter(model)
    elif "llama" in model_type:
        return LlamaAdapter(model)
    elif "mistral" in model_type:
        return MistralAdapter(model)
    elif "phi" in model_type:
        return PhiAdapter(model)
    else:
        # デフォルトはLlama形式（多くのモデルが採用）
        print(f"Warning: Unknown model type '{model_type}', using LlamaAdapter")
        return LlamaAdapter(model)


if __name__ == "__main__":
    print("Model Adapters Module")
    print("Supported models: Qwen, Llama, Mistral, Phi")
    print("Usage: adapter = get_adapter(model)")
