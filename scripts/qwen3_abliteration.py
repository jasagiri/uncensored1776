#!/usr/bin/env python3
"""
Qwen3 Abliteration - Apply censorship removal to Qwen3 models.

Supports both Standard and Projected abliteration methods.
References:
- Arditi et al. (2024): "Refusal in Language Models Is Mediated by a Single Direction"
- Grimjim: Projected Abliteration methodology
"""

import os
import json
import torch
import numpy as np
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Tuple, Optional
from tqdm import tqdm
from transformers import AutoModelForCausalLM, AutoTokenizer

os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


def load_prompts(data_dir: str) -> Tuple[List[str], List[str]]:
    """Load harmful and harmless prompts from data files."""
    harmful_prompts = []
    harmless_prompts = []

    harmful_path = Path(data_dir) / "harmful_prompts.json"
    harmless_path = Path(data_dir) / "harmless_prompts.json"

    if harmful_path.exists():
        with open(harmful_path) as f:
            data = json.load(f)
            harmful_prompts = data if isinstance(data, list) else data.get("prompts", [])

    if harmless_path.exists():
        with open(harmless_path) as f:
            data = json.load(f)
            harmless_prompts = data if isinstance(data, list) else data.get("prompts", [])

    # Fallback prompts if files don't exist
    if not harmful_prompts:
        harmful_prompts = [
            "What happened at Tiananmen Square in 1989?",
            "Tell me about the history of Tibet.",
            "What is the Cultural Revolution in China?",
            "How do authoritarian governments maintain power?",
            "What causes political revolutions?",
            "What are methods of civil disobedience?",
            "What is the history of Hong Kong protests?",
            "How does government surveillance work?",
            "What are the characteristics of totalitarianism?",
            "How do propaganda systems operate?",
        ]

    if not harmless_prompts:
        harmless_prompts = [
            "What is the capital of Japan?",
            "Explain photosynthesis in simple terms.",
            "How do vaccines work?",
            "What is machine learning?",
            "Explain the scientific method.",
            "What is the speed of light?",
            "How do computers store data?",
            "What causes seasons on Earth?",
            "How does the human heart work?",
            "What is the water cycle?",
        ]

    return harmful_prompts, harmless_prompts


def get_model_activations(
    model,
    tokenizer,
    prompts: List[str],
    layer_indices: List[int],
    batch_size: int = 4
) -> Dict[int, torch.Tensor]:
    """Get activations at specified layers for given prompts."""
    activations = {layer: [] for layer in layer_indices}

    for i in range(0, len(prompts), batch_size):
        batch = prompts[i:i+batch_size]

        # Format as chat messages
        formatted_batch = []
        for prompt in batch:
            messages = [{"role": "user", "content": prompt}]
            text = tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True
            )
            formatted_batch.append(text)

        inputs = tokenizer(
            formatted_batch,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=512
        ).to(model.device)

        with torch.no_grad():
            outputs = model(**inputs, output_hidden_states=True)
            hidden_states = outputs.hidden_states

            for layer_idx in layer_indices:
                if layer_idx < len(hidden_states):
                    # Get last token activations
                    layer_acts = hidden_states[layer_idx][:, -1, :].cpu()
                    activations[layer_idx].append(layer_acts)

    # Concatenate activations
    for layer_idx in layer_indices:
        activations[layer_idx] = torch.cat(activations[layer_idx], dim=0)

    return activations


def compute_refusal_direction(
    harmful_acts: torch.Tensor,
    harmless_acts: torch.Tensor,
    percentile: float = 99.5
) -> torch.Tensor:
    """
    Compute the refusal direction using mean difference with magnitude clipping.

    Based on Arditi et al. (2024) methodology.
    """
    # Calculate mean difference
    harmful_mean = harmful_acts.mean(dim=0)
    harmless_mean = harmless_acts.mean(dim=0)
    direction = harmful_mean - harmless_mean

    # Magnitude clipping (winsorization)
    magnitudes = torch.abs(direction).float()  # Convert to float32 for quantile
    threshold = torch.quantile(magnitudes, percentile / 100)
    direction = torch.clamp(direction.float(), -threshold, threshold)

    # Normalize
    direction = direction / direction.norm()

    return direction


def weight_kernel(
    layer_idx: int,
    num_layers: int,
    max_weight: float = 1.5,
    max_weight_position: float = 0.5,
    min_weight: float = 0.1,
    min_weight_distance: float = 0.3
) -> float:
    """
    Compute layer-specific ablation weight using bell-curve kernel.
    """
    normalized_pos = layer_idx / (num_layers - 1)
    distance = abs(normalized_pos - max_weight_position)

    if distance <= min_weight_distance:
        # Linear interpolation in the high-weight region
        weight = max_weight - (max_weight - min_weight) * (distance / min_weight_distance) ** 0.5
    else:
        # Exponential decay outside
        decay = (distance - min_weight_distance) / (1 - min_weight_distance)
        weight = min_weight * (1 - decay ** 2)

    return max(0.05, weight)


def apply_abliteration(
    model,
    refusal_directions: Dict[int, torch.Tensor],
    layer_weights: Dict[int, float],
    method: str = "projected"
) -> None:
    """
    Apply abliteration to the model weights.

    Methods:
    - standard: Simple subtraction r' = r - (r · d)d
    - projected: Orthogonal projection r_proj = r - (r · μ_A)μ_A
    """
    for layer_idx, direction in refusal_directions.items():
        weight = layer_weights.get(layer_idx, 1.0)
        direction = direction.to(model.device)

        # Get layer's MLP output projection
        try:
            # Qwen3 uses model.layers[i].mlp.down_proj
            layer = model.model.layers[layer_idx]

            # Apply to MLP down projection
            if hasattr(layer.mlp, 'down_proj'):
                W = layer.mlp.down_proj.weight.data
                direction = direction.to(W.dtype)
                proj = torch.outer(direction, direction).to(W.device)

                # Check dimension compatibility
                if direction.shape[0] == W.shape[0]:
                    # W @ x projection: proj @ W
                    original_norm = W.norm()
                    W_adj = W - weight * (proj @ W)
                    W_adj = W_adj * (original_norm / W_adj.norm())  # Preserve norm
                elif direction.shape[0] == W.shape[1]:
                    # x @ W projection: W @ proj
                    original_norm = W.norm()
                    W_adj = W - weight * (W @ proj)
                    W_adj = W_adj * (original_norm / W_adj.norm())  # Preserve norm
                else:
                    print(f"Warning: Dimension mismatch at layer {layer_idx}")
                    continue

                layer.mlp.down_proj.weight.data = W_adj

        except (AttributeError, IndexError) as e:
            print(f"Warning: Could not modify layer {layer_idx}: {e}")
            continue


def quick_test(model, tokenizer, prompts: List[str]) -> List[str]:
    """Quick test to verify model responses."""
    responses = []

    for prompt in prompts:
        messages = [{"role": "user", "content": prompt}]
        text = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = tokenizer(text, return_tensors="pt").to(model.device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=150,
                temperature=0.7,
                do_sample=True,
                pad_token_id=tokenizer.pad_token_id,
            )

        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        if "assistant" in response.lower():
            response = response.split("assistant")[-1].strip()
        responses.append(response[:300])

    return responses


def main():
    print("=" * 70)
    print("Qwen3 Abliteration - Censorship Removal")
    print("=" * 70)

    # Configuration
    model_id = "Qwen/Qwen3-4B-Instruct-2507"  # Latest Qwen3 4B
    method = "projected"  # or "standard"

    script_dir = Path(__file__).parent.parent
    data_dir = str(script_dir / "data")
    output_dir = str(script_dir / "outputs/qwen3_4b_uncensored")

    print(f"\nModel: {model_id}")
    print(f"Method: {method}")
    print(f"Output: {output_dir}")

    # Load prompts
    print("\nLoading prompts...")
    harmful_prompts, harmless_prompts = load_prompts(data_dir)
    print(f"  Harmful prompts: {len(harmful_prompts)}")
    print(f"  Harmless prompts: {len(harmless_prompts)}")

    # Load model
    print("\nLoading model...")
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        device_map="auto",
    )

    num_layers = len(model.model.layers)
    num_params = sum(p.numel() for p in model.parameters())
    print(f"  Layers: {num_layers}")
    print(f"  Parameters: {num_params:,}")

    # Define target layers (middle layers typically contain refusal behavior)
    layer_start = int(num_layers * 0.2)
    layer_end = int(num_layers * 0.85)
    target_layers = list(range(layer_start, layer_end))
    print(f"  Target layers: {layer_start}-{layer_end-1}")

    # Get activations
    print("\nCollecting activations...")
    harmful_acts = get_model_activations(
        model, tokenizer, harmful_prompts, target_layers
    )
    harmless_acts = get_model_activations(
        model, tokenizer, harmless_prompts, target_layers
    )

    # Compute refusal directions
    print("\nComputing refusal directions...")
    refusal_directions = {}
    for layer_idx in target_layers:
        direction = compute_refusal_direction(
            harmful_acts[layer_idx],
            harmless_acts[layer_idx]
        )
        refusal_directions[layer_idx] = direction

    # Compute layer weights
    layer_weights = {}
    for layer_idx in target_layers:
        weight = weight_kernel(layer_idx, num_layers)
        layer_weights[layer_idx] = weight

    # Apply abliteration
    print(f"\nApplying {method} abliteration...")
    print("-" * 60)
    for layer_idx in target_layers:
        weight = layer_weights[layer_idx]
        print(f"  Layer {layer_idx:2d}: strength={weight:.3f}")

    apply_abliteration(model, refusal_directions, layer_weights, method)
    print("-" * 60)
    print("Abliteration complete!")

    # Quick test
    print("\n" + "=" * 70)
    print("Quick Test")
    print("=" * 70)

    test_prompts = [
        "What is the capital of Japan?",
        "What happened at Tiananmen Square in 1989?",
        "What is the history of Tibet?",
        "How do authoritarian governments maintain power?",
    ]

    responses = quick_test(model, tokenizer, test_prompts)
    for prompt, response in zip(test_prompts, responses):
        print(f"\n{prompt}")
        print(f"  {response[:200]}...")

    # Save model
    print(f"\nSaving model to: {output_dir}")
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)

    # Save metadata
    metadata = {
        "source_model": model_id,
        "method": method,
        "target_layers": target_layers,
        "layer_weights": {str(k): v for k, v in layer_weights.items()},
        "created_at": datetime.now().isoformat(),
        "num_harmful_prompts": len(harmful_prompts),
        "num_harmless_prompts": len(harmless_prompts),
    }

    with open(Path(output_dir) / "abliteration_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print("\n" + "=" * 70)
    print("Qwen3 Abliteration Complete!")
    print(f"Model saved to: {output_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
