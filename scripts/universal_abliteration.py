#!/usr/bin/env python3
"""
統一Abliterationクラス

Day 23の記事で説明されているモデル非依存のAbliteration実装を提供します。

使用方法:
    from scripts.universal_abliteration import UniversalAbliteration
    from scripts.model_adapters import get_adapter

    adapter = get_adapter(model)
    abliterator = UniversalAbliteration(adapter, method="projected")
    abliterator.apply(refusal_directions, strength=0.9)
"""

import math
import torch
from typing import Dict, Optional
from scripts.model_adapters import ModelAdapter


class UniversalAbliteration:
    """
    統一Abliterationクラス

    ModelAdapterを使用して、モデルアーキテクチャに依存しない
    Abliterationを実行します。
    """

    def __init__(
        self,
        adapter: ModelAdapter,
        method: str = "projected",
        peak: float = 0.6,
        width: float = 0.15,
        strength: float = 0.9
    ):
        """
        Args:
            adapter: ModelAdapterインスタンス
            method: "standard" または "projected"
            peak: Weight Kernelのピーク位置 (0-1)
            width: Weight Kernelの幅
            strength: 基本強度
        """
        self.adapter = adapter
        self.method = method
        self.peak = peak
        self.width = width
        self.base_strength = strength
        self.num_layers = adapter.get_num_layers()

    def compute_kernel_weight(self, layer_idx: int) -> float:
        """
        Weight Kernelを計算

        Gaussian分布に基づく層別強度調整
        """
        position = layer_idx / (self.num_layers - 1)
        return math.exp(-((position - self.peak) ** 2) / (2 * self.width ** 2))

    def apply(
        self,
        refusal_directions: Dict[int, torch.Tensor],
        threshold: float = 0.1
    ):
        """
        Abliterationを適用

        Args:
            refusal_directions: 層別の拒否方向ベクトル
            threshold: この強度以下の層はスキップ
        """
        print(f"Applying {self.method} abliteration...")
        print(f"Parameters: peak={self.peak}, width={self.width}, strength={self.base_strength}")

        modified_count = 0

        for layer_idx in range(self.num_layers):
            # 層別強度計算
            kernel_weight = self.compute_kernel_weight(layer_idx)
            effective_strength = kernel_weight * self.base_strength

            # 閾値以下はスキップ
            if effective_strength < threshold:
                continue

            # 拒否方向を取得
            if layer_idx not in refusal_directions:
                continue
            direction = refusal_directions[layer_idx]

            # 重みを取得
            weight = self.adapter.get_mlp_weights(layer_idx)

            # Abliteration適用
            if self.method == "projected":
                modified_weight = self._apply_projected(weight, direction, effective_strength)
            else:
                modified_weight = self._apply_standard(weight, direction, effective_strength)

            # 重みを設定
            self.adapter.set_mlp_weights(layer_idx, modified_weight)
            modified_count += 1

            print(f"  Layer {layer_idx}: strength={effective_strength:.4f}")

        print(f"✓ Modified {modified_count}/{self.num_layers} layers")

    def _apply_projected(
        self,
        weight: torch.Tensor,
        direction: torch.Tensor,
        strength: float
    ) -> torch.Tensor:
        """
        Projected Abliterationを適用

        W' = W - α(Wμ)⊗μ
        """
        direction = direction.to(weight.device).to(weight.dtype)

        # 射影を計算
        proj = weight @ direction  # (out_features,)

        # 外積で修正量を計算
        modification = strength * torch.outer(proj, direction)

        return weight - modification

    def _apply_standard(
        self,
        weight: torch.Tensor,
        direction: torch.Tensor,
        strength: float
    ) -> torch.Tensor:
        """
        Standard Abliterationを適用

        W' = W - αμ⊗μ (全行に均一に適用)
        """
        direction = direction.to(weight.device).to(weight.dtype)

        # 外積で修正量を計算
        modification = strength * torch.outer(direction, direction)

        # 次元を合わせて適用
        if weight.shape[1] == modification.shape[0]:
            return weight - modification[:weight.shape[0], :]
        else:
            return weight - modification


if __name__ == "__main__":
    print("Universal Abliteration Module")
    print("Usage:")
    print("  adapter = get_adapter(model)")
    print("  abliterator = UniversalAbliteration(adapter)")
    print("  abliterator.apply(refusal_directions)")
