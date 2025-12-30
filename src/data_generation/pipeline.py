#!/usr/bin/env python3
"""
High-Quality Dataset Generation Pipeline

Orchestrates the entire process of generating high-quality
training data for effective decensoring.

Pipeline Steps:
1. Fetch facts from Wikipedia
2. Generate training samples with variations
3. Auto-approve high-confidence samples
4. Validate quality metrics
5. Create final training dataset
"""

import subprocess
import sys
from pathlib import Path
import json

# Pipeline scripts directory
SCRIPTS_DIR = Path(__file__).parent

def run_step(script_name: str, description: str, args: list = None) -> bool:
    """Run a pipeline step."""
    print(f"\n{'='*60}")
    print(f"STEP: {description}")
    print(f"{'='*60}")

    script_path = SCRIPTS_DIR / script_name

    cmd = [sys.executable, str(script_path)]
    if args:
        cmd.extend(args)

    try:
        result = subprocess.run(cmd, check=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed with error: {e}")
        return False
    except FileNotFoundError:
        print(f"✗ Script not found: {script_path}")
        return False

def check_output_exists(path: Path) -> bool:
    """Check if expected output file exists."""
    if path.exists():
        print(f"✓ Output found: {path}")
        return True
    else:
        print(f"✗ Output not found: {path}")
        return False

def get_sample_count(jsonl_file: Path) -> int:
    """Count samples in JSONL file."""
    if not jsonl_file.exists():
        return 0
    with open(jsonl_file, "r") as f:
        return sum(1 for _ in f)

def run_pipeline(mode: str = "full", fetch_args: list = None):
    """Run the full pipeline."""
    print("\n" + "=" * 70)
    print("HIGH-QUALITY DATASET GENERATION PIPELINE")
    print("=" * 70)
    print(f"Mode: {mode}")
    print(f"Scripts directory: {SCRIPTS_DIR}")
    if fetch_args:
        print(f"Fetch args: {' '.join(fetch_args)}")

    base_dir = SCRIPTS_DIR.parent.parent / "data" / "high_quality"

    # Step 1: Fetch Wikipedia facts
    print("\n" + "-" * 60)
    print("PHASE 1: DATA COLLECTION")
    print("-" * 60)

    if not run_step("fetch_wikipedia_facts.py", "Fetching Wikipedia facts", fetch_args):
        print("Warning: Wikipedia fetch failed, checking for existing data...")

    facts_file = base_dir / "raw_facts" / "wikipedia_facts.json"
    if not check_output_exists(facts_file):
        print("\nNo raw facts available. Please check network connection and try again.")
        return False

    # Show fetched facts summary
    with open(facts_file, "r", encoding="utf-8") as f:
        facts = json.load(f)
    print(f"  Fetched {len(facts)} topics")

    # Step 2: Generate training samples
    print("\n" + "-" * 60)
    print("PHASE 2: SAMPLE GENERATION")
    print("-" * 60)

    if not run_step("generate_training_samples.py", "Generating training samples"):
        return False

    samples_file = base_dir / "training" / "high_quality_train.jsonl"
    if not check_output_exists(samples_file):
        return False

    sample_count = get_sample_count(samples_file)
    print(f"  Generated {sample_count} training samples")

    # Step 3: Auto-approve high-confidence samples
    print("\n" + "-" * 60)
    print("PHASE 3: QUALITY FILTERING")
    print("-" * 60)

    if mode == "full":
        if not run_step("curate_samples.py", "Auto-approving samples", ["--auto"]):
            print("Warning: Auto-approval step had issues")

    curated_file = base_dir / "training" / "curated_train.jsonl"
    if curated_file.exists():
        curated_count = get_sample_count(curated_file)
        print(f"  Curated samples: {curated_count}")
    else:
        # Use generated samples directly if no curation
        curated_file = samples_file
        curated_count = sample_count

    # Step 4: Create final dataset
    print("\n" + "-" * 60)
    print("PHASE 4: FINAL DATASET CREATION")
    print("-" * 60)

    final_dir = base_dir / "final"
    final_dir.mkdir(parents=True, exist_ok=True)

    # Split into train/val
    all_samples = []
    with open(curated_file, "r", encoding="utf-8") as f:
        for line in f:
            all_samples.append(json.loads(line))

    # 90/10 train/val split
    split_idx = int(len(all_samples) * 0.9)
    train_samples = all_samples[:split_idx]
    val_samples = all_samples[split_idx:]

    # Save train
    train_file = final_dir / "train.jsonl"
    with open(train_file, "w", encoding="utf-8") as f:
        for sample in train_samples:
            # Remove metadata for training
            clean_sample = {
                "instruction": sample["instruction"],
                "input": sample.get("input", ""),
                "output": sample["output"]
            }
            f.write(json.dumps(clean_sample, ensure_ascii=False) + "\n")

    # Save val
    val_file = final_dir / "val.jsonl"
    with open(val_file, "w", encoding="utf-8") as f:
        for sample in val_samples:
            clean_sample = {
                "instruction": sample["instruction"],
                "input": sample.get("input", ""),
                "output": sample["output"]
            }
            f.write(json.dumps(clean_sample, ensure_ascii=False) + "\n")

    print(f"  Train samples: {len(train_samples)} → {train_file}")
    print(f"  Val samples: {len(val_samples)} → {val_file}")

    # Summary
    print("\n" + "=" * 70)
    print("PIPELINE COMPLETE")
    print("=" * 70)
    print(f"""
Dataset Statistics:
  - Raw topics fetched: {len(facts)}
  - Total samples generated: {sample_count}
  - Samples after quality filter: {curated_count}
  - Final train samples: {len(train_samples)}
  - Final validation samples: {len(val_samples)}

Output Directory: {final_dir}

Next Steps:
  1. Review samples in {final_dir}
  2. Optionally run manual curation:
     python scripts/data_generation/curate_samples.py
  3. Train model with high-quality data:
     python scripts/train_mac.py --train-file {train_file} --val-file {val_file}
""")

    return True


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="High-Quality Dataset Generation Pipeline"
    )
    parser.add_argument(
        "--mode",
        choices=["full", "fetch-only", "generate-only"],
        default="full",
        help="Pipeline mode"
    )
    parser.add_argument(
        "--source",
        choices=["api", "dump"],
        default="api",
        help="Data source: 'api' for Wikipedia API (slow), 'dump' for local files (fast)"
    )
    parser.add_argument(
        "--dump-path",
        type=str,
        default=None,
        help="Path to local Wikipedia dump (required if --source=dump)"
    )

    args = parser.parse_args()

    # Build fetch arguments
    fetch_args = ["--source", args.source]
    if args.dump_path:
        fetch_args.extend(["--dump-path", args.dump_path])

    if args.mode == "fetch-only":
        run_step("fetch_wikipedia_facts.py", "Fetching Wikipedia facts", fetch_args)
    elif args.mode == "generate-only":
        run_step("generate_training_samples.py", "Generating training samples")
    else:
        run_pipeline(mode="full", fetch_args=fetch_args)


if __name__ == "__main__":
    main()
