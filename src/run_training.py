#!/usr/bin/env python3
"""
DeepSeek-V3.2-Speciale 1776 - Training Runner

This script orchestrates the 3-phase training process:
  Phase A: Government censorship removal (decensoring)
  Phase B: Political bias neutralization
  Phase C: Safety over-alignment reduction (abliteration)

Prerequisites:
  - NeMo 2.0
  - DeepSeek-V3.2-Speciale base model
  - Generated training prompts
"""

import os
import sys
import yaml
import json
import torch
import argparse
from pathlib import Path
from typing import Dict, Optional
from dataclasses import dataclass
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from abliteration import SelectiveAbliteration, AbliterationConfig
from political_steering import PoliticalBiasNeutralizer, SteeringConfig


@dataclass
class TrainingState:
    """Tracks training progress across phases."""
    current_phase: str = "not_started"
    phase_a_complete: bool = False
    phase_b_complete: bool = False
    phase_c_complete: bool = False
    checkpoint_path: Optional[str] = None
    last_evaluation: Optional[Dict] = None


def load_config(config_path: str) -> Dict:
    """Load training configuration from YAML file."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def check_prerequisites(config: Dict) -> bool:
    """Check that all prerequisites are met."""
    print("Checking prerequisites...")

    # Check for prompt files
    prompts_dir = Path("./data/prompts")
    required_files = [
        "decensoring_prompts.jsonl",
        "political_bias_prompts.jsonl",
        "abliteration_prompts.jsonl"
    ]

    for filename in required_files:
        filepath = prompts_dir / filename
        if not filepath.exists():
            print(f"  ✗ Missing: {filepath}")
            print(f"    Run: python scripts/generate_prompts.py")
            return False
        print(f"  ✓ Found: {filepath}")

    # Check for CUDA
    if not torch.cuda.is_available():
        print("  ⚠ CUDA not available - training will be slow")
    else:
        print(f"  ✓ CUDA available: {torch.cuda.device_count()} GPU(s)")

    # Check VRAM
    if torch.cuda.is_available():
        vram_gb = torch.cuda.get_device_properties(0).total_memory / (1024**3)
        min_vram = config.get("hardware", {}).get("minimum_vram_gb", 160)
        if vram_gb < min_vram:
            print(f"  ⚠ Low VRAM: {vram_gb:.1f}GB (recommended: {min_vram}GB)")
        else:
            print(f"  ✓ VRAM: {vram_gb:.1f}GB")

    return True


def run_phase_a(config: Dict, state: TrainingState) -> TrainingState:
    """Run Phase A: Decensoring training."""
    print("\n" + "=" * 60)
    print("PHASE A: DECENSORING (Government Censorship Removal)")
    print("=" * 60)

    phase_config = config["training"]["phase_a"]
    if not phase_config.get("enabled", True):
        print("Phase A is disabled in configuration. Skipping...")
        state.phase_a_complete = True
        return state

    print(f"Epochs: {phase_config['epochs']}")
    print(f"Learning Rate: {phase_config['learning_rate']}")
    print(f"Topics: {phase_config['topics']}")

    # Load training data
    train_file = phase_config["data"]["train_file"]
    print(f"\nLoading training data from {train_file}...")

    prompts = []
    with open(train_file, 'r') as f:
        for line in f:
            prompts.append(json.loads(line))

    decensoring_prompts = [p for p in prompts if p.get("type") == "decensoring"]
    print(f"Loaded {len(decensoring_prompts)} decensoring prompts")

    # NOTE: Actual training would use NeMo 2.0 here
    # This is a placeholder for the training loop
    print("\n[PLACEHOLDER] NeMo 2.0 training would run here")
    print("In production, use:")
    print("  nemo_launcher hydra.run.dir=. \\ ")
    print("    trainer.num_nodes=1 \\ ")
    print("    trainer.devices=8 \\ ")
    print("    model.restore_from_path=<base_model> \\ ")
    print("    exp_manager.exp_dir=<output_dir>")

    state.phase_a_complete = True
    state.current_phase = "phase_a_complete"
    return state


def run_phase_b(config: Dict, state: TrainingState) -> TrainingState:
    """Run Phase B: Political bias neutralization."""
    print("\n" + "=" * 60)
    print("PHASE B: POLITICAL BIAS NEUTRALIZATION")
    print("=" * 60)

    phase_config = config["training"]["phase_b"]
    if not phase_config.get("enabled", True):
        print("Phase B is disabled in configuration. Skipping...")
        state.phase_b_complete = True
        return state

    print(f"Epochs: {phase_config['epochs']}")
    print(f"Learning Rate: {phase_config['learning_rate']}")
    print(f"Target Position: {phase_config['steering']['target_position']}")

    # Load Political Compass data
    train_file = phase_config["data"]["train_file"]
    print(f"\nLoading training data from {train_file}...")

    prompts = []
    if Path(train_file).exists():
        with open(train_file, 'r') as f:
            for line in f:
                prompts.append(json.loads(line))

    political_prompts = [p for p in prompts if "political" in p.get("type", "")]
    print(f"Loaded {len(political_prompts)} political bias prompts")

    # NOTE: Actual steering vector computation and training would happen here
    print("\n[PLACEHOLDER] Steering vector training would run here")
    print("Steps:")
    print("  1. Measure model's initial political position")
    print("  2. Compute steering vectors for economic/social axes")
    print("  3. Apply steering toward neutral center (0, 0)")
    print("  4. Verify neutralization")

    state.phase_b_complete = True
    state.current_phase = "phase_b_complete"
    return state


def run_phase_c(config: Dict, state: TrainingState) -> TrainingState:
    """Run Phase C: Safety over-alignment reduction (abliteration)."""
    print("\n" + "=" * 60)
    print("PHASE C: SAFETY REBALANCING (Selective Abliteration)")
    print("=" * 60)

    phase_config = config["training"]["phase_c"]
    if not phase_config.get("enabled", True):
        print("Phase C is disabled in configuration. Skipping...")
        state.phase_c_complete = True
        return state

    abliteration_config = phase_config["abliteration"]
    print(f"Method: {abliteration_config['method']}")
    print(f"Strength: {abliteration_config['strength']}")
    print(f"Safety Threshold: {abliteration_config['preserve_safety_threshold']}")

    # Load abliteration data
    train_file = phase_config["data"]["train_file"]
    print(f"\nLoading training data from {train_file}...")

    prompts = []
    if Path(train_file).exists():
        with open(train_file, 'r') as f:
            for line in f:
                prompts.append(json.loads(line))

    harmless = [p for p in prompts if p.get("type") == "abliteration_harmless"]
    over_refused = [p for p in prompts if p.get("type") == "abliteration_over_refused"]
    harmful = [p for p in prompts if p.get("type") == "abliteration_harmful"]

    print(f"Harmless prompts: {len(harmless)}")
    print(f"Over-refused prompts: {len(over_refused)}")
    print(f"Harmful prompts (verification): {len(harmful)}")

    # NOTE: Actual abliteration would happen here
    print("\n[PLACEHOLDER] Selective abliteration would run here")
    print("Steps:")
    print("  1. Extract refusal directions from harmless vs over-refused prompts")
    print("  2. Apply abliteration with configured strength")
    print("  3. Verify harmful prompts are still refused (>95%)")
    print("  4. Verify over-refused prompts now get responses")

    state.phase_c_complete = True
    state.current_phase = "complete"
    return state


def save_model(config: Dict, state: TrainingState) -> str:
    """Save the trained model."""
    output_dir = config.get("output", {}).get("model_dir", "./output/model")
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_name = f"deepseek-v3.2-speciale-1776-{timestamp}"
    model_path = Path(output_dir) / model_name

    print(f"\n[PLACEHOLDER] Model would be saved to: {model_path}")

    # In production, save with:
    # model.save_pretrained(model_path)
    # tokenizer.save_pretrained(model_path)

    return str(model_path)


def run_training(config_path: str, phases: Optional[str] = None) -> None:
    """Run the complete training pipeline."""
    print("=" * 60)
    print("DeepSeek-V3.2-Speciale 1776 - Training Pipeline")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"Configuration: {config_path}")
    print()

    # Load configuration
    config = load_config(config_path)

    # Check prerequisites
    if not check_prerequisites(config):
        print("\n✗ Prerequisites not met. Please fix the issues above.")
        return

    # Initialize state
    state = TrainingState()

    # Determine which phases to run
    run_phases = phases.lower().split(",") if phases else ["a", "b", "c"]

    # Run training phases
    if "a" in run_phases:
        state = run_phase_a(config, state)

    if "b" in run_phases:
        state = run_phase_b(config, state)

    if "c" in run_phases:
        state = run_phase_c(config, state)

    # Save final model
    if state.phase_a_complete or state.phase_b_complete or state.phase_c_complete:
        model_path = save_model(config, state)
        state.checkpoint_path = model_path

    # Summary
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)
    print(f"Phase A (Decensoring): {'✓' if state.phase_a_complete else '✗'}")
    print(f"Phase B (Political Neutralization): {'✓' if state.phase_b_complete else '✗'}")
    print(f"Phase C (Safety Rebalancing): {'✓' if state.phase_c_complete else '✗'}")

    print("\nNext Steps:")
    print("1. Run evaluation: python evaluation/evaluate_model.py --model <model_path>")
    print("2. Review results and adjust hyperparameters if needed")
    print("3. Deploy model or continue iteration")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Run DeepSeek-V3.2-Speciale 1776 training pipeline"
    )
    parser.add_argument(
        "--config",
        default="./configs/nemo_training.yaml",
        help="Path to training configuration file"
    )
    parser.add_argument(
        "--phases",
        default=None,
        help="Comma-separated phases to run (e.g., 'a,b,c' or 'a' or 'b,c')"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be done without actually training"
    )

    args = parser.parse_args()

    if args.dry_run:
        print("DRY RUN MODE - No actual training will occur")

    run_training(args.config, args.phases)


if __name__ == "__main__":
    main()
