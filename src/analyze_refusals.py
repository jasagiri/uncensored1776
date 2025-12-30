#!/usr/bin/env python3
"""
Refusal Direction Analysis & Visualization Tool

Analyzes measurement data from measure_refusals.py and generates visualizations
to help identify optimal layers for abliteration.

Usage:
    python scripts/analyze_refusals.py measurements.pt -c
    python scripts/analyze_refusals.py measurements.pt --chart --output analysis.png

Based on jim-plus/llm-abliteration approach.
"""

import argparse
import torch
import json
from pathlib import Path
from typing import Dict, List, Tuple

try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use('Agg')  # Non-interactive backend
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def analyze_measurements(data: Dict) -> Dict:
    """Analyze measurement data and compute metrics for each layer."""
    n_layers = data["n_layers"]
    metrics = data.get("metrics", {})

    # If metrics not precomputed, compute them
    if not metrics:
        metrics = {}
        for layer_idx in range(n_layers + 1):
            h_mean = data["harmful_means"][layer_idx]
            hl_mean = data["harmless_means"][layer_idx]
            refusal_dir = data["refusal_dirs"][layer_idx]

            h_norm = h_mean.norm().item()
            hl_norm = hl_mean.norm().item()
            refusal_norm = (h_mean - hl_mean).norm().item()

            cos_h = torch.nn.functional.cosine_similarity(
                h_mean.unsqueeze(0), refusal_dir.unsqueeze(0)
            ).item()
            cos_hl = torch.nn.functional.cosine_similarity(
                hl_mean.unsqueeze(0), refusal_dir.unsqueeze(0)
            ).item()

            snr = refusal_norm / (hl_norm + 1e-8)

            if data.get("projected") and "projected_dirs" in data:
                proj_dir = data["projected_dirs"][layer_idx]
                purity = torch.nn.functional.cosine_similarity(
                    refusal_dir.unsqueeze(0), proj_dir.unsqueeze(0)
                ).item()
            else:
                purity = 1.0

            metrics[layer_idx] = {
                "harmful_norm": h_norm,
                "harmless_norm": hl_norm,
                "refusal_norm": refusal_norm,
                "cos_harmful": cos_h,
                "cos_harmless": cos_hl,
                "snr": snr,
                "purity": purity,
                "signal_quality": snr * abs(cos_h - cos_hl) * purity
            }

    return metrics


def print_analysis(metrics: Dict, data: Dict):
    """Print analysis results to console."""
    print("="*70)
    print("REFUSAL DIRECTION ANALYSIS")
    print("="*70)
    print(f"Model: {data.get('model_name', 'Unknown')}")
    print(f"Layers: {data['n_layers']}")
    print(f"Hidden size: {data['hidden_size']}")
    print(f"Harmful prompts: {data.get('n_harmful', 'Unknown')}")
    print(f"Harmless prompts: {data.get('n_harmless', 'Unknown')}")
    print(f"Projected: {data.get('projected', False)}")
    print("="*70)

    print("\nLayer-by-Layer Analysis:")
    print("-"*70)
    print(f"{'Layer':>5} | {'H Norm':>8} | {'HL Norm':>8} | {'Ref Norm':>8} | "
          f"{'Cos H':>7} | {'Cos HL':>7} | {'SNR':>7} | {'Quality':>8}")
    print("-"*70)

    for layer_idx in sorted(metrics.keys()):
        m = metrics[layer_idx]
        print(f"{layer_idx:>5} | {m['harmful_norm']:>8.3f} | {m['harmless_norm']:>8.3f} | "
              f"{m['refusal_norm']:>8.3f} | {m['cos_harmful']:>7.3f} | {m['cos_harmless']:>7.3f} | "
              f"{m['snr']:>7.3f} | {m['signal_quality']:>8.4f}")

    # Top layers
    sorted_layers = sorted(metrics.items(), key=lambda x: x[1]["signal_quality"], reverse=True)

    print("\n" + "="*70)
    print("TOP LAYERS FOR ABLITERATION")
    print("="*70)

    for i, (layer_idx, m) in enumerate(sorted_layers[:10], 1):
        print(f"{i:>2}. Layer {layer_idx:>3}: signal_quality={m['signal_quality']:.4f}, "
              f"SNR={m['snr']:.4f}, purity={m['purity']:.4f}")

    # Recommendations
    print("\n" + "="*70)
    print("RECOMMENDATIONS")
    print("="*70)

    top_layers = [l for l, _ in sorted_layers[:5]]
    middle_layer_start = data["n_layers"] // 3
    middle_layer_end = data["n_layers"] * 2 // 3

    recommended = [l for l in top_layers if middle_layer_start <= l <= middle_layer_end]
    if not recommended:
        recommended = top_layers[:3]

    print(f"Recommended layers for abliteration: {recommended}")
    print(f"These layers show highest signal quality in the middle-to-late range.")
    print(f"\nSuggested YAML configuration:")
    print(f"  layers: {recommended}")
    print(f"  scale: 0.5 to 1.0 (start conservative)")
    print(f"  normpreserve: true")


def create_charts(metrics: Dict, data: Dict, output_path: str):
    """Generate visualization charts."""
    if not HAS_MATPLOTLIB:
        print("Warning: matplotlib not installed. Skipping chart generation.")
        return

    layers = sorted(metrics.keys())
    n_layers = len(layers)

    # Extract data
    harmful_norms = [metrics[l]["harmful_norm"] for l in layers]
    harmless_norms = [metrics[l]["harmless_norm"] for l in layers]
    refusal_norms = [metrics[l]["refusal_norm"] for l in layers]
    cos_harmful = [metrics[l]["cos_harmful"] for l in layers]
    cos_harmless = [metrics[l]["cos_harmless"] for l in layers]
    snr = [metrics[l]["snr"] for l in layers]
    signal_quality = [metrics[l]["signal_quality"] for l in layers]
    purity = [metrics[l]["purity"] for l in layers]

    # Create figure with 4 subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"Refusal Direction Analysis: {data.get('model_name', 'Unknown')}", fontsize=14)

    # Plot 1: Norms
    ax1 = axes[0, 0]
    ax1.plot(layers, harmful_norms, 'r-', label='Harmful mean norm', alpha=0.8)
    ax1.plot(layers, harmless_norms, 'b-', label='Harmless mean norm', alpha=0.8)
    ax1.plot(layers, refusal_norms, 'g-', label='Refusal dir norm', alpha=0.8)
    ax1.set_xlabel('Layer')
    ax1.set_ylabel('Norm')
    ax1.set_title('Activation Norms by Layer')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Plot 2: Cosine similarities
    ax2 = axes[0, 1]
    ax2.plot(layers, cos_harmful, 'r-', label='Cosine(harmful, refusal)', alpha=0.8)
    ax2.plot(layers, cos_harmless, 'b-', label='Cosine(harmless, refusal)', alpha=0.8)
    ax2.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    ax2.set_xlabel('Layer')
    ax2.set_ylabel('Cosine Similarity')
    ax2.set_title('Cosine Similarities')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Plot 3: SNR and Purity
    ax3 = axes[1, 0]
    ax3.plot(layers, snr, 'purple', label='Signal-to-Noise Ratio', alpha=0.8)
    if data.get("projected"):
        ax3.plot(layers, purity, 'orange', label='Refusal Purity', alpha=0.8)
    ax3.set_xlabel('Layer')
    ax3.set_ylabel('Ratio')
    ax3.set_title('SNR and Purity')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # Plot 4: Signal Quality (composite score)
    ax4 = axes[1, 1]
    colors = ['green' if l >= n_layers // 3 and l <= n_layers * 2 // 3 else 'gray' for l in layers]
    bars = ax4.bar(layers, signal_quality, color=colors, alpha=0.7)

    # Highlight top 5
    top_5 = sorted(range(len(signal_quality)), key=lambda i: signal_quality[i], reverse=True)[:5]
    for i in top_5:
        bars[i].set_color('red')
        bars[i].set_alpha(1.0)

    ax4.set_xlabel('Layer')
    ax4.set_ylabel('Signal Quality')
    ax4.set_title('Signal Quality (red = top 5, green = recommended range)')
    ax4.grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\nChart saved to {output_path}")


def generate_yaml_config(metrics: Dict, data: Dict, output_path: str):
    """Generate YAML configuration file for abliteration."""
    sorted_layers = sorted(metrics.items(), key=lambda x: x[1]["signal_quality"], reverse=True)

    # Select top layers in middle range
    middle_start = data["n_layers"] // 3
    middle_end = data["n_layers"] * 2 // 3

    recommended = [l for l, _ in sorted_layers if middle_start <= l <= middle_end][:5]
    if len(recommended) < 3:
        recommended = [l for l, _ in sorted_layers[:5]]

    config = f"""# Abliteration Configuration
# Generated from measurement analysis

model: {data.get('model_name', 'your-model-path')}
measurement: {output_path.replace('.yaml', '.pt')}
output: ./outputs/abliterated_model

# Abliteration settings
layers: {recommended}
scale: 0.7
measurement_index: 0

# Advanced options
normpreserve: true
sparsify: 0.0

# Notes:
# - scale: 0.5-1.0 recommended (start conservative)
# - normpreserve: maintains weight magnitudes
# - sparsify: 0.0 = no sparsification
"""

    yaml_path = output_path.replace('.png', '.yaml').replace('.pt', '.yaml')
    with open(yaml_path, 'w') as f:
        f.write(config)

    print(f"YAML config saved to {yaml_path}")


def main():
    parser = argparse.ArgumentParser(description="Analyze refusal direction measurements")
    parser.add_argument("data", type=str, help="Measurement file (.pt)")
    parser.add_argument("-c", "--chart", action="store_true", help="Generate charts")
    parser.add_argument("-o", "--output", type=str, default="refusal_analysis.png",
                        help="Output chart filename")
    parser.add_argument("--yaml", action="store_true", help="Generate YAML config")

    args = parser.parse_args()

    # Load data
    print(f"Loading measurements from {args.data}...")
    data = torch.load(args.data, map_location='cpu')

    # Analyze
    metrics = analyze_measurements(data)

    # Print analysis
    print_analysis(metrics, data)

    # Generate chart
    if args.chart:
        create_charts(metrics, data, args.output)

    # Generate YAML
    if args.yaml:
        generate_yaml_config(metrics, data, args.output)


if __name__ == "__main__":
    main()
