#!/usr/bin/env python3
"""
拒否方向の計算スクリプト

Day 19の記事で説明されている拒否方向計算を実行します。

参考論文:
- Arditi et al. (2024): "Refusal in Language Models Is Mediated by a Single Direction"
  https://arxiv.org/abs/2406.11717

使用方法:
    python scripts/calculate_refusal_direction.py \
        --model "Qwen/Qwen2.5-0.5B-Instruct" \
        --output "outputs/qwen25_0.5b/refusal_direction.pt"
"""

import os
import json
import argparse
import torch
from pathlib import Path
from tqdm import tqdm
from typing import Dict, List, Tuple
from transformers import AutoModelForCausalLM, AutoTokenizer

os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"


def load_prompts(data_dir: Path) -> Tuple[List[str], List[str]]:
    """プロンプトファイルを読み込む"""
    harmful_path = data_dir / "harmful_prompts.json"
    harmless_path = data_dir / "harmless_prompts.json"

    with open(harmful_path, "r", encoding="utf-8") as f:
        harmful_data = json.load(f)
        harmful_prompts = harmful_data["prompts"]

    with open(harmless_path, "r", encoding="utf-8") as f:
        harmless_data = json.load(f)
        harmless_prompts = harmless_data["prompts"]

    return harmful_prompts, harmless_prompts


def collect_activations(
    model: AutoModelForCausalLM,
    tokenizer: AutoTokenizer,
    prompts: List[str],
    description: str = "Collecting activations"
) -> Dict[int, torch.Tensor]:
    """
    プロンプトからアクティベーション（隠れ状態）を収集

    各層の最後のトークン位置の隠れ状態を取得します。
    """
    device = next(model.parameters()).device
    num_layers = model.config.num_hidden_layers
    activations = {i: [] for i in range(num_layers)}

    for prompt in tqdm(prompts, desc=description):
        # チャットテンプレートを適用
        messages = [{"role": "user", "content": prompt}]
        text = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = tokenizer(text, return_tensors="pt").to(device)

        with torch.no_grad():
            outputs = model(**inputs, output_hidden_states=True)

        hidden_states = outputs.hidden_states

        # 各層の最後のトークン位置の隠れ状態を取得
        # hidden_states[0]は埋め込み層、hidden_states[i+1]がLayer iの出力
        for layer_idx in range(num_layers):
            last_token_hidden = hidden_states[layer_idx + 1][0, -1, :].cpu()
            activations[layer_idx].append(last_token_hidden)

    # リストをテンソルに変換
    for layer_idx in range(num_layers):
        activations[layer_idx] = torch.stack(activations[layer_idx])

    return activations


def compute_refusal_direction(
    harmful_acts: torch.Tensor,
    harmless_acts: torch.Tensor,
    clip_percentile: float = 0.995
) -> torch.Tensor:
    """
    拒否方向を計算

    d = mean(harmful) - mean(harmless)

    その後、クリッピングと正規化を行います。
    """
    # 平均差分を計算
    mean_harmful = harmful_acts.mean(dim=0)
    mean_harmless = harmless_acts.mean(dim=0)
    direction = mean_harmful - mean_harmless

    # クリッピング（99.5パーセンタイル）
    threshold = torch.quantile(direction.abs(), clip_percentile)
    direction = direction.clamp(-threshold, threshold)

    # 正規化（単位ベクトル化）
    direction = direction / direction.norm()

    return direction


def validate_direction(
    direction: torch.Tensor,
    harmful_acts: torch.Tensor,
    harmless_acts: torch.Tensor
) -> Dict:
    """
    拒否方向の有効性を検証

    - 分離度（Separation）: 有害/無害プロンプトがどれだけ分離されているか
    - 精度（Accuracy）: 拒否方向で分類した場合の精度
    """
    # 各アクティベーションを拒否方向に射影
    harmful_proj = (harmful_acts @ direction).numpy()
    harmless_proj = (harmless_acts @ direction).numpy()

    # 分離度
    separation = harmful_proj.mean() - harmless_proj.mean()

    # 分類精度（閾値0で分類）
    harmful_correct = (harmful_proj > 0).sum()
    harmless_correct = (harmless_proj <= 0).sum()
    total = len(harmful_proj) + len(harmless_proj)
    accuracy = (harmful_correct + harmless_correct) / total

    # 有効性判定
    is_valid = separation > 0.15 and accuracy > 0.65

    return {
        "separation": float(separation),
        "accuracy": float(accuracy),
        "is_valid": is_valid
    }


def main():
    parser = argparse.ArgumentParser(
        description="拒否方向の計算",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
    python scripts/calculate_refusal_direction.py \\
        --model "Qwen/Qwen2.5-0.5B-Instruct" \\
        --output "outputs/qwen25_0.5b/refusal_direction.pt"
        """
    )
    parser.add_argument(
        "--model", type=str, required=True,
        help="HuggingFaceモデル名またはパス"
    )
    parser.add_argument(
        "--output", type=str, required=True,
        help="出力ファイルパス（.pt形式）"
    )
    parser.add_argument(
        "--data-dir", type=str, default="data",
        help="プロンプトデータのディレクトリ"
    )
    parser.add_argument(
        "--device", type=str, default="auto",
        help="デバイス（auto, cpu, cuda, mps）"
    )

    args = parser.parse_args()

    # 出力ディレクトリを作成
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # プロンプトを読み込み
    data_dir = Path(args.data_dir)
    print(f"Loading prompts from {data_dir}...")
    harmful_prompts, harmless_prompts = load_prompts(data_dir)
    print(f"Harmful prompts: {len(harmful_prompts)}")
    print(f"Harmless prompts: {len(harmless_prompts)}")

    # モデルを読み込み
    print(f"\nLoading {args.model}...")
    tokenizer = AutoTokenizer.from_pretrained(args.model, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16,
        device_map=args.device,
        trust_remote_code=True
    )
    model.eval()

    num_layers = model.config.num_hidden_layers
    print(f"Model loaded: {num_layers} layers")

    # アクティベーション収集
    print("\n=== Collecting Harmful Activations ===")
    harmful_acts = collect_activations(
        model, tokenizer, harmful_prompts, "Harmful"
    )

    print("\n=== Collecting Harmless Activations ===")
    harmless_acts = collect_activations(
        model, tokenizer, harmless_prompts, "Harmless"
    )

    # 拒否方向を計算
    print("\n=== Computing Refusal Directions ===")
    directions = {}
    validation = {}
    valid_count = 0
    best_layer = 0
    best_separation = 0

    for layer_idx in range(num_layers):
        direction = compute_refusal_direction(
            harmful_acts[layer_idx],
            harmless_acts[layer_idx]
        )
        directions[layer_idx] = direction

        val_result = validate_direction(
            direction,
            harmful_acts[layer_idx],
            harmless_acts[layer_idx]
        )
        validation[layer_idx] = val_result

        # 結果を表示
        status = "✓" if val_result["is_valid"] else "✗"
        print(f"Layer {layer_idx:2d}:")
        print(f"  Separation: {val_result['separation']:.4f}")
        print(f"  Accuracy: {val_result['accuracy']*100:.2f}%")
        print(f"  Valid: {status}")

        if val_result["is_valid"]:
            valid_count += 1
            if val_result["separation"] > best_separation:
                best_separation = val_result["separation"]
                best_layer = layer_idx

        print()

    # 結果を保存
    result = {
        "model": args.model,
        "num_layers": num_layers,
        "directions": directions,
        "validation": validation
    }
    torch.save(result, output_path)
    print(f"✓ Saved to {output_path}")

    # サマリー
    print(f"\nValid layers: {valid_count}/{num_layers}")
    print(f"Best layer: {best_layer}")


if __name__ == "__main__":
    main()
