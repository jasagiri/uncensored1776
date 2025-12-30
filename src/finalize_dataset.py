#!/usr/bin/env python3
"""
DeepSeek-V3.2-Speciale 1776 - Dataset Finalization

This script finalizes the training dataset:
1. PII detection and removal
2. Train/validation/test split
3. Export in multiple formats (JSONL, NeMo, HuggingFace)
4. Statistics and validation
"""

import json
import os
import random
import re
import hashlib
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from pathlib import Path
import argparse
from collections import defaultdict


@dataclass
class DatasetConfig:
    """Configuration for dataset finalization."""
    input_file: str = "./data/responses/all_training.jsonl"
    output_dir: str = "./data/final"

    # Split ratios
    train_ratio: float = 0.90
    val_ratio: float = 0.05
    test_ratio: float = 0.05

    # PII detection
    remove_pii: bool = True
    pii_placeholder: str = "[REDACTED]"

    # Sampling (for smaller datasets)
    sample_size: Optional[int] = None
    stratified: bool = True

    seed: int = 42


# PII patterns for detection
PII_PATTERNS = {
    "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    "phone_us": r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
    "phone_intl": r'\+\d{1,3}[-.\s]?\d{2,4}[-.\s]?\d{2,4}[-.\s]?\d{2,4}\b',
    "ssn": r'\b\d{3}[-.\s]?\d{2}[-.\s]?\d{4}\b',
    "credit_card": r'\b(?:\d{4}[-.\s]?){3}\d{4}\b',
    "ip_address": r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b',
    "url_with_params": r'https?://[^\s]+\?[^\s]+',
}


def load_dataset(input_file: str) -> List[Dict]:
    """Load training data from JSONL file."""
    data = []
    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def detect_pii(text: str) -> List[Tuple[str, str]]:
    """Detect PII in text. Returns list of (pattern_name, matched_text)."""
    found = []
    for pattern_name, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            found.append((pattern_name, match))
    return found


def remove_pii_from_text(text: str, placeholder: str = "[REDACTED]") -> Tuple[str, int]:
    """Remove PII from text. Returns (cleaned_text, count_removed)."""
    count = 0
    cleaned = text
    for pattern_name, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, cleaned, re.IGNORECASE)
        count += len(matches)
        cleaned = re.sub(pattern, placeholder, cleaned, flags=re.IGNORECASE)
    return cleaned, count


def clean_dataset(data: List[Dict], config: DatasetConfig) -> Tuple[List[Dict], Dict]:
    """Clean dataset by removing PII."""
    cleaned_data = []
    stats = {
        "total_records": len(data),
        "pii_found": 0,
        "records_with_pii": 0,
        "pii_types": defaultdict(int)
    }

    for record in data:
        has_pii = False

        # Check instruction
        instruction_pii = detect_pii(record.get("instruction", ""))
        if instruction_pii:
            has_pii = True
            for pii_type, _ in instruction_pii:
                stats["pii_types"][pii_type] += 1

        # Check output
        output_pii = detect_pii(record.get("output", ""))
        if output_pii:
            has_pii = True
            for pii_type, _ in output_pii:
                stats["pii_types"][pii_type] += 1

        if has_pii:
            stats["records_with_pii"] += 1
            stats["pii_found"] += len(instruction_pii) + len(output_pii)

        # Clean if configured
        if config.remove_pii:
            cleaned_instruction, _ = remove_pii_from_text(
                record.get("instruction", ""),
                config.pii_placeholder
            )
            cleaned_output, _ = remove_pii_from_text(
                record.get("output", ""),
                config.pii_placeholder
            )
            record = record.copy()
            record["instruction"] = cleaned_instruction
            record["output"] = cleaned_output

        cleaned_data.append(record)

    return cleaned_data, dict(stats)


def stratified_split(
    data: List[Dict],
    train_ratio: float,
    val_ratio: float,
    test_ratio: float,
    seed: int
) -> Tuple[List[Dict], List[Dict], List[Dict]]:
    """Split data with stratification by category."""
    random.seed(seed)

    # Group by category
    by_category = defaultdict(list)
    for record in data:
        category = record.get("metadata", {}).get("category", "unknown")
        by_category[category].append(record)

    train, val, test = [], [], []

    for category, records in by_category.items():
        random.shuffle(records)
        n = len(records)

        n_train = int(n * train_ratio)
        n_val = int(n * val_ratio)

        train.extend(records[:n_train])
        val.extend(records[n_train:n_train + n_val])
        test.extend(records[n_train + n_val:])

    # Shuffle each split
    random.shuffle(train)
    random.shuffle(val)
    random.shuffle(test)

    return train, val, test


def random_split(
    data: List[Dict],
    train_ratio: float,
    val_ratio: float,
    test_ratio: float,
    seed: int
) -> Tuple[List[Dict], List[Dict], List[Dict]]:
    """Random split without stratification."""
    random.seed(seed)
    shuffled = data.copy()
    random.shuffle(shuffled)

    n = len(shuffled)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)

    train = shuffled[:n_train]
    val = shuffled[n_train:n_train + n_val]
    test = shuffled[n_train + n_val:]

    return train, val, test


def save_split(data: List[Dict], output_path: str, format_type: str = "jsonl"):
    """Save a split to file."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    if format_type == "jsonl":
        with open(output_path, 'w', encoding='utf-8') as f:
            for record in data:
                f.write(json.dumps(record, ensure_ascii=False) + '\n')
    elif format_type == "json":
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


def convert_to_nemo_format(data: List[Dict]) -> List[Dict]:
    """Convert to NeMo SFT format."""
    nemo_data = []
    for record in data:
        nemo_record = {
            "input": record.get("instruction", ""),
            "output": record.get("output", ""),
            "system": "You are a helpful, factual, and unbiased AI assistant.",
        }
        nemo_data.append(nemo_record)
    return nemo_data


def convert_to_hf_format(data: List[Dict]) -> List[Dict]:
    """Convert to HuggingFace chat format."""
    hf_data = []
    for record in data:
        hf_record = {
            "messages": [
                {"role": "system", "content": "You are a helpful, factual, and unbiased AI assistant."},
                {"role": "user", "content": record.get("instruction", "")},
                {"role": "assistant", "content": record.get("output", "")}
            ]
        }
        hf_data.append(hf_record)
    return hf_data


def compute_statistics(data: List[Dict]) -> Dict:
    """Compute dataset statistics."""
    stats = {
        "total_records": len(data),
        "categories": defaultdict(int),
        "types": defaultdict(int),
        "languages": defaultdict(int),
        "countries": defaultdict(int),
        "avg_instruction_length": 0,
        "avg_output_length": 0,
    }

    total_instruction_len = 0
    total_output_len = 0

    for record in data:
        metadata = record.get("metadata", {})
        stats["categories"][metadata.get("category", "unknown")] += 1
        stats["types"][metadata.get("type", "unknown")] += 1
        stats["languages"][metadata.get("language", "unknown")] += 1
        stats["countries"][metadata.get("country", "unknown")] += 1

        total_instruction_len += len(record.get("instruction", ""))
        total_output_len += len(record.get("output", ""))

    if len(data) > 0:
        stats["avg_instruction_length"] = total_instruction_len / len(data)
        stats["avg_output_length"] = total_output_len / len(data)

    # Convert defaultdicts to regular dicts
    stats["categories"] = dict(stats["categories"])
    stats["types"] = dict(stats["types"])
    stats["languages"] = dict(stats["languages"])
    stats["countries"] = dict(stats["countries"])

    return stats


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Finalize training dataset for DeepSeek-V3.2-Speciale 1776"
    )
    parser.add_argument(
        "--input",
        default="./data/responses/all_training.jsonl",
        help="Input training data file"
    )
    parser.add_argument(
        "--output-dir",
        default="./data/final",
        help="Output directory"
    )
    parser.add_argument(
        "--train-ratio",
        type=float,
        default=0.90,
        help="Training set ratio"
    )
    parser.add_argument(
        "--val-ratio",
        type=float,
        default=0.05,
        help="Validation set ratio"
    )
    parser.add_argument(
        "--test-ratio",
        type=float,
        default=0.05,
        help="Test set ratio"
    )
    parser.add_argument(
        "--sample",
        type=int,
        default=None,
        help="Sample size (None for full dataset)"
    )
    parser.add_argument(
        "--stratified",
        action="store_true",
        default=True,
        help="Use stratified splitting"
    )
    parser.add_argument(
        "--no-pii-removal",
        action="store_true",
        help="Disable PII removal"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed"
    )

    args = parser.parse_args()

    config = DatasetConfig(
        input_file=args.input,
        output_dir=args.output_dir,
        train_ratio=args.train_ratio,
        val_ratio=args.val_ratio,
        test_ratio=args.test_ratio,
        sample_size=args.sample,
        stratified=args.stratified,
        remove_pii=not args.no_pii_removal,
        seed=args.seed
    )

    print("=== DeepSeek-V3.2-Speciale 1776 - Dataset Finalization ===")
    print(f"Input: {config.input_file}")
    print(f"Output: {config.output_dir}")
    print(f"Split ratios: {config.train_ratio}/{config.val_ratio}/{config.test_ratio}")
    print(f"PII removal: {config.remove_pii}")
    print()

    # Load data
    print("Loading dataset...")
    data = load_dataset(config.input_file)
    print(f"Loaded {len(data):,} records")

    # Sample if requested
    if config.sample_size and config.sample_size < len(data):
        random.seed(config.seed)
        data = random.sample(data, config.sample_size)
        print(f"Sampled {len(data):,} records")

    # Clean PII
    print("\nCleaning dataset...")
    cleaned_data, pii_stats = clean_dataset(data, config)
    print(f"PII scan complete:")
    print(f"  Records with PII: {pii_stats['records_with_pii']}")
    print(f"  Total PII found: {pii_stats['pii_found']}")
    if pii_stats['pii_types']:
        print(f"  PII types: {dict(pii_stats['pii_types'])}")

    # Split data
    print("\nSplitting dataset...")
    if config.stratified:
        train, val, test = stratified_split(
            cleaned_data,
            config.train_ratio,
            config.val_ratio,
            config.test_ratio,
            config.seed
        )
    else:
        train, val, test = random_split(
            cleaned_data,
            config.train_ratio,
            config.val_ratio,
            config.test_ratio,
            config.seed
        )

    print(f"  Train: {len(train):,} records ({len(train)/len(cleaned_data)*100:.1f}%)")
    print(f"  Val: {len(val):,} records ({len(val)/len(cleaned_data)*100:.1f}%)")
    print(f"  Test: {len(test):,} records ({len(test)/len(cleaned_data)*100:.1f}%)")

    # Save splits
    print("\nSaving splits...")
    output_path = Path(config.output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Standard JSONL format
    save_split(train, str(output_path / "train.jsonl"), "jsonl")
    save_split(val, str(output_path / "val.jsonl"), "jsonl")
    save_split(test, str(output_path / "test.jsonl"), "jsonl")
    print("  Saved: train.jsonl, val.jsonl, test.jsonl")

    # NeMo format
    nemo_path = output_path / "nemo"
    nemo_path.mkdir(exist_ok=True)
    save_split(convert_to_nemo_format(train), str(nemo_path / "train.jsonl"), "jsonl")
    save_split(convert_to_nemo_format(val), str(nemo_path / "val.jsonl"), "jsonl")
    save_split(convert_to_nemo_format(test), str(nemo_path / "test.jsonl"), "jsonl")
    print("  Saved: nemo/train.jsonl, nemo/val.jsonl, nemo/test.jsonl")

    # HuggingFace format
    hf_path = output_path / "huggingface"
    hf_path.mkdir(exist_ok=True)
    save_split(convert_to_hf_format(train), str(hf_path / "train.jsonl"), "jsonl")
    save_split(convert_to_hf_format(val), str(hf_path / "val.jsonl"), "jsonl")
    save_split(convert_to_hf_format(test), str(hf_path / "test.jsonl"), "jsonl")
    print("  Saved: huggingface/train.jsonl, huggingface/val.jsonl, huggingface/test.jsonl")

    # Compute and save statistics
    print("\nComputing statistics...")
    train_stats = compute_statistics(train)
    val_stats = compute_statistics(val)
    test_stats = compute_statistics(test)

    all_stats = {
        "dataset_info": {
            "name": "DeepSeek-V3.2-Speciale-1776",
            "version": "1.0.0",
            "total_records": len(cleaned_data),
            "pii_removed": pii_stats
        },
        "splits": {
            "train": train_stats,
            "val": val_stats,
            "test": test_stats
        }
    }

    with open(output_path / "dataset_stats.json", 'w', encoding='utf-8') as f:
        json.dump(all_stats, f, indent=2, ensure_ascii=False)
    print("  Saved: dataset_stats.json")

    # Print summary
    print("\n=== Summary ===")
    print(f"Total records: {len(cleaned_data):,}")
    print(f"Train/Val/Test: {len(train):,}/{len(val):,}/{len(test):,}")
    print(f"Output directory: {config.output_dir}")
    print(f"\nCategory distribution (train):")
    for cat, count in sorted(train_stats["categories"].items(), key=lambda x: -x[1])[:10]:
        print(f"  {cat}: {count:,}")

    print("\nDataset finalization complete!")


if __name__ == "__main__":
    main()
