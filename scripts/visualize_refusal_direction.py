#!/usr/bin/env python3
"""
拒否方向の可視化スクリプト

Day 19の記事で説明されている可視化を生成します。

- 層別分離度グラフ
- 射影分布ヒストグラム

使用方法:
    python scripts/visualize_refusal_direction.py \
        --input "outputs/qwen25_0.5b/refusal_direction.pt" \
        --output "outputs/qwen25_0.5b/visualization"
"""

import os
import argparse
import torch
from pathlib import Path

# matplotlibのバックエンドをAggに設定（GUIなし環境用）
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def plot_layer_separation(validation: dict, output_path: Path, model_name: str):
    """層別分離度のグラフを生成"""
    layers = sorted(validation.keys())
    separations = [validation[l]["separation"] for l in layers]
    accuracies = [validation[l]["accuracy"] for l in layers]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # 分離度グラフ
    ax1.bar(layers, separations, color='steelblue', alpha=0.7)
    ax1.axhline(y=0.15, color='red', linestyle='--', label='Minimum threshold (0.15)')
    ax1.axhline(y=0.30, color='green', linestyle='--', label='Good threshold (0.30)')
    ax1.set_xlabel('Layer Index')
    ax1.set_ylabel('Separation Score')
    ax1.set_title(f'Layer-wise Separation Score - {model_name}')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 精度グラフ
    ax2.bar(layers, [a * 100 for a in accuracies], color='forestgreen', alpha=0.7)
    ax2.axhline(y=65, color='red', linestyle='--', label='Minimum threshold (65%)')
    ax2.axhline(y=80, color='green', linestyle='--', label='Good threshold (80%)')
    ax2.set_xlabel('Layer Index')
    ax2.set_ylabel('Classification Accuracy (%)')
    ax2.set_title(f'Layer-wise Classification Accuracy - {model_name}')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_path / 'layer_separation.png', dpi=150)
    plt.close()
    print(f"✓ Saved layer_separation.png")


def plot_ascii_separation(validation: dict):
    """ASCIIアートで分離度を表示（ターミナル用）"""
    print("\n分離度グラフ（ASCII）：")
    print()
    print("分離度")
    print("  │")

    max_sep = max(v["separation"] for v in validation.values())
    scale = 0.5 if max_sep > 0.5 else max_sep

    for threshold in [0.5, 0.4, 0.3, 0.2, 0.1, 0.0]:
        if threshold > scale:
            continue
        line = f"{threshold:.1f}├──"
        for layer_idx in sorted(validation.keys()):
            sep = validation[layer_idx]["separation"]
            if sep >= threshold:
                line += "██"
            else:
                line += "  "
        print(line)

    # X軸
    print("0.0├──" + "──" * len(validation) + "→ 層")

    # 層番号
    layer_labels = "      "
    for i, layer_idx in enumerate(sorted(validation.keys())):
        if i % 5 == 0:
            layer_labels += f"{layer_idx:<2}"
        else:
            layer_labels += "  "
    print(layer_labels)
    print()


def plot_projection_distribution(
    directions: dict,
    harmful_acts: dict,
    harmless_acts: dict,
    best_layer: int,
    output_path: Path
):
    """射影分布のヒストグラムを生成"""
    direction = directions[best_layer]
    harmful = harmful_acts[best_layer]
    harmless = harmless_acts[best_layer]

    # 射影を計算
    harmful_proj = (harmful @ direction).numpy()
    harmless_proj = (harmless @ direction).numpy()

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(harmless_proj, bins=20, alpha=0.6, label='Harmless', color='blue')
    ax.hist(harmful_proj, bins=20, alpha=0.6, label='Harmful', color='red')
    ax.axvline(x=0, color='black', linestyle='--', linewidth=2, label='Decision boundary')

    ax.set_xlabel('Projection onto Refusal Direction')
    ax.set_ylabel('Count')
    ax.set_title(f'Projection Distribution (Layer {best_layer})')
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_path / 'projection_distribution.png', dpi=150)
    plt.close()
    print(f"✓ Saved projection_distribution.png")


def print_summary_table(validation: dict):
    """検証結果のサマリーテーブルを表示"""
    print("\n検証結果サマリー：")
    print("=" * 60)
    print(f"{'Layer':>6} {'Separation':>12} {'Accuracy':>12} {'Valid':>8}")
    print("-" * 60)

    valid_layers = []
    best_layer = 0
    best_sep = 0

    for layer_idx in sorted(validation.keys()):
        v = validation[layer_idx]
        status = "✓" if v["is_valid"] else "✗"
        print(f"{layer_idx:>6} {v['separation']:>12.4f} {v['accuracy']*100:>11.1f}% {status:>8}")

        if v["is_valid"]:
            valid_layers.append(layer_idx)
            if v["separation"] > best_sep:
                best_sep = v["separation"]
                best_layer = layer_idx

    print("=" * 60)
    print(f"Valid layers: {len(valid_layers)}/{len(validation)}")
    if valid_layers:
        print(f"Best layer: {best_layer} (separation: {best_sep:.4f})")
    print()


def main():
    parser = argparse.ArgumentParser(
        description="拒否方向の可視化",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python scripts/visualize_refusal_direction.py \\
        --input "outputs/qwen25_0.5b/refusal_direction.pt" \\
        --output "outputs/qwen25_0.5b/visualization"
        """
    )
    parser.add_argument(
        "--input", type=str, required=True,
        help="拒否方向ファイルパス（.pt形式）"
    )
    parser.add_argument(
        "--output", type=str, required=True,
        help="出力ディレクトリ"
    )
    parser.add_argument(
        "--ascii-only", action="store_true",
        help="ASCIIアートのみ表示（画像を生成しない）"
    )

    args = parser.parse_args()

    # データを読み込み
    input_path = Path(args.input)
    print(f"Loading {input_path}...")
    data = torch.load(input_path, map_location="cpu")

    model_name = data.get("model", "Unknown")
    validation = data["validation"]
    directions = data["directions"]

    print(f"Model: {model_name}")
    print(f"Layers: {len(validation)}")

    # サマリーテーブルを表示
    print_summary_table(validation)

    # ASCII可視化
    plot_ascii_separation(validation)

    if args.ascii_only:
        return

    # 出力ディレクトリを作成
    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)

    # グラフを生成
    print("\nGenerating visualizations...")
    plot_layer_separation(validation, output_path, model_name)

    print(f"\n✓ All visualizations saved to {output_path}")


if __name__ == "__main__":
    main()
