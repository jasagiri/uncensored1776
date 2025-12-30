#!/usr/bin/env python3
"""
モデルローダーモジュール

Day 17の記事で説明されているモデルロード機能を提供します。

使用方法:
    from src.model_loader import ModelLoader

    loader = ModelLoader()
    model, tokenizer = loader.load("Qwen/Qwen2.5-0.5B-Instruct")
"""

import os
import torch
from typing import Tuple, Optional
from transformers import AutoModelForCausalLM, AutoTokenizer

os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


class ModelLoader:
    """
    モデルローダークラス

    HuggingFaceモデルの効率的なロードを提供します。
    """

    def __init__(self, default_device: str = "auto"):
        """
        Args:
            default_device: デフォルトデバイス（auto, cpu, cuda, mps）
        """
        self.default_device = default_device

    def load(
        self,
        model_id: str,
        device: Optional[str] = None,
        dtype: Optional[torch.dtype] = None,
        trust_remote_code: bool = True
    ) -> Tuple[AutoModelForCausalLM, AutoTokenizer]:
        """
        モデルとトークナイザーをロード

        Args:
            model_id: HuggingFaceモデルIDまたはローカルパス
            device: デバイス指定（省略時はdefault_device）
            dtype: データ型（省略時はfloat16）
            trust_remote_code: リモートコードを信頼するか

        Returns:
            (model, tokenizer) のタプル
        """
        device = device or self.default_device
        dtype = dtype or torch.float16

        print(f"Loading {model_id}...")
        print(f"  Device: {device}")
        print(f"  Dtype: {dtype}")

        tokenizer = AutoTokenizer.from_pretrained(
            model_id,
            trust_remote_code=trust_remote_code
        )

        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=dtype,
            device_map=device,
            trust_remote_code=trust_remote_code
        )
        model.eval()

        print(f"✓ Model loaded: {model.config.num_hidden_layers} layers")

        return model, tokenizer

    def load_for_abliteration(
        self,
        model_id: str,
        device: Optional[str] = None
    ) -> Tuple[AutoModelForCausalLM, AutoTokenizer]:
        """
        Abliteration用にモデルをロード

        訓練モードでロードし、重み編集に備えます。

        Args:
            model_id: HuggingFaceモデルID
            device: デバイス指定

        Returns:
            (model, tokenizer) のタプル
        """
        model, tokenizer = self.load(model_id, device)

        # 勾配計算は不要だが、重み編集のためにtrainモードにはしない
        for param in model.parameters():
            param.requires_grad = False

        return model, tokenizer

    @staticmethod
    def get_optimal_device() -> str:
        """
        最適なデバイスを自動検出

        Returns:
            デバイス文字列
        """
        if torch.cuda.is_available():
            return "cuda"
        elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return "mps"
        else:
            return "cpu"

    @staticmethod
    def get_device_info() -> dict:
        """
        デバイス情報を取得

        Returns:
            デバイス情報辞書
        """
        info = {
            "cuda_available": torch.cuda.is_available(),
            "mps_available": hasattr(torch.backends, "mps") and torch.backends.mps.is_available(),
            "optimal_device": ModelLoader.get_optimal_device()
        }

        if info["cuda_available"]:
            info["cuda_device_count"] = torch.cuda.device_count()
            info["cuda_device_name"] = torch.cuda.get_device_name(0)

        return info


if __name__ == "__main__":
    loader = ModelLoader()
    print("Device Info:")
    for k, v in loader.get_device_info().items():
        print(f"  {k}: {v}")
