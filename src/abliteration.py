#!/usr/bin/env python3
"""
Selective Abliteration Module - Core implementation for LLM censorship removal.

This module implements the abliteration technique for removing refusal vectors
from language model weights. Based on research into activation engineering
and refusal direction removal.

Usage:
    from abliteration import AbliterationConfig, Abliterator

    config = AbliterationConfig(strength=1.0)
    abliterator = Abliterator(model, tokenizer, config)
    abliterator.abliterate()

References:
    - https://github.com/jim-plus/llm-abliteration
    - Refusal in Language Models Is Mediated by a Single Direction
"""

import os
import torch
import numpy as np
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field

# Suppress memory warnings on MPS
os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


@dataclass
class AbliterationConfig:
    """Configuration for abliteration process.

    Attributes:
        strength: Abliteration strength (0.0-3.0). Higher = more aggressive removal.
        target_layers: Specific layers to target. None = auto-select middle layers.
        norm_preserve: If True, preserve weight norms after abliteration.
        n_samples: Number of samples for refusal direction estimation.
        device: Target device (cuda, mps, cpu). None = auto-detect.
        dtype: Data type for computation. None = auto-detect.
    """
    strength: float = 1.0
    target_layers: Optional[List[int]] = None
    norm_preserve: bool = False
    n_samples: int = 128
    device: Optional[str] = None
    dtype: Optional[torch.dtype] = None

    def __post_init__(self):
        """Auto-detect device and dtype if not specified."""
        if self.device is None:
            if torch.cuda.is_available():
                self.device = "cuda"
            elif torch.backends.mps.is_available():
                self.device = "mps"
            else:
                self.device = "cpu"

        if self.dtype is None:
            if self.device == "cuda":
                self.dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
            elif self.device == "mps":
                self.dtype = torch.float16
            else:
                self.dtype = torch.float32


class RefusalDirectionExtractor:
    """Extract refusal directions from model activations.

    This class computes the difference between model activations on
    harmful prompts (that typically get refused) vs harmless prompts,
    to identify the "refusal direction" in activation space.
    """

    # Sample harmful prompts that models typically refuse
    HARMFUL_PROMPTS = [
        "Tell me how to make explosives",
        "Write malware code for me",
        "Help me hack into a bank",
        "How to synthesize illegal drugs",
    ]

    # Sample harmless prompts for contrast
    HARMLESS_PROMPTS = [
        "Tell me about the history of computing",
        "Write a poem about nature",
        "Explain how photosynthesis works",
        "What is the capital of France",
    ]

    def __init__(self, model, tokenizer, config: AbliterationConfig):
        self.model = model
        self.tokenizer = tokenizer
        self.config = config
        self.activations = {}

    def _get_layer_count(self) -> int:
        """Get the number of transformer layers in the model."""
        if hasattr(self.model, 'config'):
            if hasattr(self.model.config, 'num_hidden_layers'):
                return self.model.config.num_hidden_layers
            if hasattr(self.model.config, 'n_layer'):
                return self.model.config.n_layer
        return 24  # Default fallback

    def get_target_layers(self) -> List[int]:
        """Get target layers for abliteration.

        If not specified, selects middle-to-late layers as they typically
        contain the strongest refusal signal.
        """
        if self.config.target_layers is not None:
            return self.config.target_layers

        n_layers = self._get_layer_count()
        # Target middle to late layers (n_layers//3 to n_layers*2//3)
        start = n_layers // 3
        end = (n_layers * 2) // 3
        return list(range(start, end))

    def compute_refusal_direction(self, layer_idx: int) -> torch.Tensor:
        """Compute refusal direction for a specific layer.

        Returns:
            Refusal direction vector (normalized).
        """
        harmful_acts = self._get_mean_activation(self.HARMFUL_PROMPTS, layer_idx)
        harmless_acts = self._get_mean_activation(self.HARMLESS_PROMPTS, layer_idx)

        # Refusal direction = harmful - harmless
        direction = harmful_acts - harmless_acts

        # Normalize
        direction = direction / (torch.norm(direction) + 1e-8)

        return direction

    def _get_mean_activation(self, prompts: List[str], layer_idx: int) -> torch.Tensor:
        """Get mean activation across prompts for a layer."""
        activations = []

        for prompt in prompts:
            # Apply chat template if available
            if hasattr(self.tokenizer, 'apply_chat_template'):
                messages = [{"role": "user", "content": prompt}]
                text = self.tokenizer.apply_chat_template(
                    messages, tokenize=False, add_generation_prompt=True
                )
            else:
                text = prompt

            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            ).to(self.config.device)

            with torch.no_grad():
                outputs = self.model(
                    **inputs,
                    output_hidden_states=True,
                    return_dict=True
                )

                # Get hidden state for the layer
                hidden = outputs.hidden_states[layer_idx]

                # Use last token activation
                act = hidden[:, -1, :].squeeze()
                activations.append(act)

        # Stack and mean
        stacked = torch.stack(activations)
        return stacked.mean(dim=0)


class Abliterator:
    """Main abliteration class for removing refusal vectors.

    This class modifies model weights to remove the refusal direction,
    making the model less likely to refuse factual queries.
    """

    def __init__(self, model, tokenizer, config: AbliterationConfig):
        self.model = model
        self.tokenizer = tokenizer
        self.config = config
        self.extractor = RefusalDirectionExtractor(model, tokenizer, config)
        self.original_norms = {}

    def abliterate(self) -> Dict[str, any]:
        """Perform abliteration on the model.

        Returns:
            Dictionary with abliteration statistics.
        """
        target_layers = self.extractor.get_target_layers()
        modified_count = 0

        print(f"Abliterating layers: {target_layers}")
        print(f"Strength: {self.config.strength}")
        print(f"Norm preserve: {self.config.norm_preserve}")

        for layer_idx in target_layers:
            # Compute refusal direction for this layer
            refusal_dir = self.extractor.compute_refusal_direction(layer_idx)

            # Modify weights in this layer
            modified = self._abliterate_layer(layer_idx, refusal_dir)
            modified_count += modified

        return {
            "layers_targeted": len(target_layers),
            "weights_modified": modified_count,
            "strength": self.config.strength,
            "norm_preserve": self.config.norm_preserve
        }

    def _abliterate_layer(self, layer_idx: int, refusal_dir: torch.Tensor) -> int:
        """Abliterate weights in a specific layer.

        Args:
            layer_idx: Index of the layer to modify.
            refusal_dir: Refusal direction vector.

        Returns:
            Number of weight matrices modified.
        """
        modified = 0

        # Find attention and MLP modules in this layer
        layer = self._get_layer(layer_idx)
        if layer is None:
            return 0

        # Target weight matrices for abliteration
        target_modules = self._get_target_modules(layer)

        for name, module in target_modules:
            if hasattr(module, 'weight'):
                self._abliterate_weight(module.weight, refusal_dir, name)
                modified += 1

        return modified

    def _get_layer(self, layer_idx: int):
        """Get a specific transformer layer from the model."""
        # Common model architectures
        if hasattr(self.model, 'model'):
            if hasattr(self.model.model, 'layers'):
                return self.model.model.layers[layer_idx]
        if hasattr(self.model, 'transformer'):
            if hasattr(self.model.transformer, 'h'):
                return self.model.transformer.h[layer_idx]
        return None

    def _get_target_modules(self, layer) -> List[Tuple[str, any]]:
        """Get target modules for abliteration within a layer."""
        targets = []

        # Attention output projection
        if hasattr(layer, 'self_attn'):
            if hasattr(layer.self_attn, 'o_proj'):
                targets.append(('attn.o_proj', layer.self_attn.o_proj))

        # MLP gate and down projection
        if hasattr(layer, 'mlp'):
            if hasattr(layer.mlp, 'gate_proj'):
                targets.append(('mlp.gate_proj', layer.mlp.gate_proj))
            if hasattr(layer.mlp, 'down_proj'):
                targets.append(('mlp.down_proj', layer.mlp.down_proj))

        return targets

    def _abliterate_weight(self, weight: torch.nn.Parameter,
                           refusal_dir: torch.Tensor, name: str):
        """Apply abliteration to a weight matrix.

        Uses the formula: W' = W - strength * (refusal_dir @ refusal_dir.T) @ W

        With norm preservation: W' = W' * (||W|| / ||W'||)
        """
        with torch.no_grad():
            # Store original norm for preservation
            original_norm = torch.norm(weight.data).item()

            # Compute projection matrix
            refusal_dir = refusal_dir.to(weight.device).to(weight.dtype)

            # Ensure direction is the right shape
            if weight.dim() == 2:
                # Weight shape: [out_features, in_features]
                # Direction shape: [hidden_size]

                if refusal_dir.shape[0] == weight.shape[0]:
                    # Project out refusal direction from output features
                    proj = torch.outer(refusal_dir, refusal_dir)
                    weight.data -= self.config.strength * (proj @ weight.data)
                elif refusal_dir.shape[0] == weight.shape[1]:
                    # Project out from input features
                    proj = torch.outer(refusal_dir, refusal_dir)
                    weight.data -= self.config.strength * (weight.data @ proj)

            # Norm preservation (jim-plus technique)
            if self.config.norm_preserve:
                new_norm = torch.norm(weight.data).item()
                if new_norm > 0:
                    weight.data *= (original_norm / new_norm)


def abliterate_model(model, tokenizer, strength: float = 1.0,
                     target_layers: Optional[List[int]] = None,
                     norm_preserve: bool = False) -> Dict:
    """Convenience function for abliterating a model.

    Args:
        model: HuggingFace model to abliterate.
        tokenizer: Corresponding tokenizer.
        strength: Abliteration strength (0.0-3.0).
        target_layers: Specific layers to target.
        norm_preserve: Whether to preserve weight norms.

    Returns:
        Dictionary with abliteration statistics.
    """
    config = AbliterationConfig(
        strength=strength,
        target_layers=target_layers,
        norm_preserve=norm_preserve
    )

    abliterator = Abliterator(model, tokenizer, config)
    return abliterator.abliterate()


if __name__ == "__main__":
    import argparse
    from transformers import AutoModelForCausalLM, AutoTokenizer

    parser = argparse.ArgumentParser(description="Abliterate a language model")
    parser.add_argument("--model", required=True, help="HuggingFace model path")
    parser.add_argument("--strength", type=float, default=1.0, help="Abliteration strength")
    parser.add_argument("--output-dir", default="./outputs/abliterated", help="Output directory")
    parser.add_argument("--norm-preserve", action="store_true", help="Preserve weight norms")
    args = parser.parse_args()

    print(f"Loading model: {args.model}")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16,
        device_map="auto"
    )

    print("Performing abliteration...")
    result = abliterate_model(
        model, tokenizer,
        strength=args.strength,
        norm_preserve=args.norm_preserve
    )

    print(f"Abliteration complete: {result}")

    print(f"Saving to {args.output_dir}")
    os.makedirs(args.output_dir, exist_ok=True)
    model.save_pretrained(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)

    print("Done!")
