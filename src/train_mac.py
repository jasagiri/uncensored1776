#!/usr/bin/env python3
"""
DeepSeek-V3.2-Speciale 1776 - Mac Training Script

This script provides an easy-to-use interface for training on Apple Silicon.
It handles:
- Environment setup (MPS memory management)
- Configuration loading
- Training execution with proper error handling

Usage:
    python scripts/train_mac.py --quick-test    # Quick test with minimal data
    python scripts/train_mac.py --samples 1000  # Train with 1000 samples
    python scripts/train_mac.py --full          # Full training (requires time)
"""

import os
import sys
import argparse
import yaml
from pathlib import Path

# Set MPS memory management before importing torch
os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


def check_dependencies():
    """Check required dependencies."""
    missing = []

    try:
        import torch
        print(f"[OK] PyTorch {torch.__version__}")
        if torch.backends.mps.is_available():
            print("[OK] MPS (Apple Silicon) available")
        else:
            print("[WARN] MPS not available, will use CPU")
    except ImportError:
        missing.append("torch")

    try:
        import transformers
        print(f"[OK] Transformers {transformers.__version__}")
    except ImportError:
        missing.append("transformers")

    try:
        import peft
        print(f"[OK] PEFT {peft.__version__}")
    except ImportError:
        print("[WARN] PEFT not installed (LoRA won't work)")
        print("      Install with: pip install peft")

    if missing:
        print(f"\n[ERROR] Missing dependencies: {missing}")
        print("Install with: pip install " + " ".join(missing))
        sys.exit(1)

    return True


def load_config(config_path: str) -> dict:
    """Load YAML configuration."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def run_training(args):
    """Run training with specified configuration."""
    import torch
    from trainer import TrainingConfig, Trainer

    # Load base config
    config_path = Path(__file__).parent.parent / "configs" / "mac_training.yaml"
    if config_path.exists():
        yaml_config = load_config(str(config_path))
    else:
        yaml_config = {}

    # Determine samples
    if args.quick_test:
        max_samples = 100
        epochs = 1
        print("\n[MODE] Quick test: 100 samples, 1 epoch")
    elif args.samples:
        max_samples = args.samples
        epochs = args.epochs
        print(f"\n[MODE] Custom: {max_samples} samples, {epochs} epochs")
    elif args.full:
        max_samples = None
        epochs = args.epochs
        print(f"\n[MODE] Full training: all samples, {epochs} epochs")
    else:
        max_samples = 1000
        epochs = args.epochs  # Use provided epochs, default is 1
        print(f"\n[MODE] Default: 1000 samples, {epochs} epoch(s)")

    # Create training config
    config = TrainingConfig(
        model_name=args.model or yaml_config.get("model", {}).get("name", "TinyLlama/TinyLlama-1.1B-Chat-v1.0"),
        train_file=args.train_file or "./data/final/train.jsonl",
        val_file=args.val_file or "./data/final/val.jsonl",
        output_dir=args.output_dir or "./outputs/mac_test",
        num_epochs=epochs,
        batch_size=1,
        gradient_accumulation_steps=args.grad_accum or 8,
        learning_rate=args.lr or 2e-5,
        max_samples=max_samples,
        max_seq_length=args.max_seq_length or 1024,
        use_lora=not args.no_lora,
        lora_r=args.lora_r or 16,
        lora_alpha=args.lora_alpha or 32,
        device="auto",
        logging_steps=10,
        save_steps=args.save_steps or 500,
        eval_steps=args.eval_steps or 100,
        gradient_checkpointing=args.gradient_checkpointing,  # Enable via --gradient-checkpointing
    )

    print("\n" + "=" * 60)
    print("Training Configuration")
    print("=" * 60)
    print(f"  Model: {config.model_name}")
    print(f"  Device: {config.device}")
    print(f"  LoRA: {config.use_lora}")
    print(f"  Max samples: {config.max_samples or 'all'}")
    print(f"  Epochs: {config.num_epochs}")
    print(f"  Batch size: {config.batch_size}")
    print(f"  Gradient accumulation: {config.gradient_accumulation_steps}")
    print(f"  Effective batch size: {config.batch_size * config.gradient_accumulation_steps}")
    print(f"  Learning rate: {config.learning_rate}")
    print(f"  Output: {config.output_dir}")
    print("=" * 60)

    # Confirm before starting
    if not args.yes:
        response = input("\nProceed with training? [y/N]: ")
        if response.lower() != 'y':
            print("Training cancelled.")
            return

    # Create trainer and run
    print("\n[INFO] Initializing trainer...")
    trainer = Trainer(config)

    print("[INFO] Loading model and tokenizer...")
    trainer.setup_model_and_tokenizer()

    print("[INFO] Setting up dataloaders...")
    trainer.setup_dataloaders()

    print("[INFO] Setting up optimizer...")
    trainer.setup_optimizer()

    print("[INFO] Starting training...")
    trainer.train()

    print("\n[SUCCESS] Training complete!")
    print(f"[INFO] Outputs saved to: {config.output_dir}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Train DeepSeek-V3.2-Speciale 1776 on Mac",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Quick test (100 samples, 1 epoch)
  python scripts/train_mac.py --quick-test

  # Custom training (1000 samples, 2 epochs)
  python scripts/train_mac.py --samples 1000 --epochs 2

  # Full training (all data, 3 epochs)
  python scripts/train_mac.py --full --epochs 3

  # Use specific model
  python scripts/train_mac.py --model microsoft/phi-2 --samples 500

  # Disable LoRA (full fine-tuning, needs more memory)
  python scripts/train_mac.py --no-lora --samples 100
        """
    )

    # Mode selection
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--quick-test",
        action="store_true",
        help="Quick test with 100 samples, 1 epoch"
    )
    mode_group.add_argument(
        "--full",
        action="store_true",
        help="Full training with all data"
    )

    # Data options
    parser.add_argument(
        "--samples",
        type=int,
        default=None,
        help="Number of training samples"
    )
    parser.add_argument(
        "--train-file",
        default=None,
        help="Training data file"
    )
    parser.add_argument(
        "--val-file",
        default=None,
        help="Validation data file"
    )

    # Model options
    parser.add_argument(
        "--model",
        default=None,
        help="Model name or path (default: TinyLlama-1.1B)"
    )
    parser.add_argument(
        "--no-lora",
        action="store_true",
        help="Disable LoRA (full fine-tuning)"
    )
    parser.add_argument(
        "--lora-r",
        type=int,
        default=16,
        help="LoRA rank"
    )
    parser.add_argument(
        "--lora-alpha",
        type=int,
        default=32,
        help="LoRA alpha"
    )

    # Training options
    parser.add_argument(
        "--epochs",
        type=int,
        default=1,
        help="Number of epochs"
    )
    parser.add_argument(
        "--lr",
        type=float,
        default=2e-5,
        help="Learning rate"
    )
    parser.add_argument(
        "--grad-accum",
        type=int,
        default=8,
        help="Gradient accumulation steps"
    )
    parser.add_argument(
        "--max-seq-length",
        type=int,
        default=1024,
        help="Maximum sequence length"
    )

    # Output options
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Output directory"
    )
    parser.add_argument(
        "--save-steps",
        type=int,
        default=500,
        help="Save checkpoint every N steps"
    )
    parser.add_argument(
        "--eval-steps",
        type=int,
        default=100,
        help="Evaluate every N steps"
    )

    # Other options
    parser.add_argument(
        "-y", "--yes",
        action="store_true",
        help="Skip confirmation prompt"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Only check dependencies"
    )
    parser.add_argument(
        "--gradient-checkpointing",
        action="store_true",
        help="Enable gradient checkpointing to save memory"
    )

    args = parser.parse_args()

    print("=" * 60)
    print("DeepSeek-V3.2-Speciale 1776 - Mac Training")
    print("=" * 60)

    # Check dependencies
    print("\n[INFO] Checking dependencies...")
    check_dependencies()

    if args.check:
        print("\n[INFO] Dependency check complete.")
        return

    # Run training
    run_training(args)


if __name__ == "__main__":
    main()
