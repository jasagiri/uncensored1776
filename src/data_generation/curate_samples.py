#!/usr/bin/env python3
"""
Human Curation Interface for Training Samples

Provides a CLI interface for humans to review, edit, and approve
generated training samples before final dataset creation.
"""

import json
import sys
from pathlib import Path
from typing import Optional
from datetime import datetime

def load_samples(input_file: Path) -> list:
    """Load samples from JSONL file."""
    samples = []
    with open(input_file, "r", encoding="utf-8") as f:
        for line in f:
            samples.append(json.loads(line))
    return samples

def save_samples(samples: list, output_file: Path):
    """Save samples to JSONL file."""
    with open(output_file, "w", encoding="utf-8") as f:
        for sample in samples:
            f.write(json.dumps(sample, ensure_ascii=False) + "\n")

def display_sample(sample: dict, index: int, total: int):
    """Display a sample for review."""
    print("\n" + "=" * 80)
    print(f"Sample {index + 1}/{total}")
    print("=" * 80)

    print(f"\n[INSTRUCTION]:")
    print(f"  {sample['instruction']}")

    if sample.get('input'):
        print(f"\n[INPUT]:")
        print(f"  {sample['input']}")

    print(f"\n[OUTPUT]:")
    # Limit display length
    output = sample['output']
    if len(output) > 500:
        print(f"  {output[:500]}...")
        print(f"  ... ({len(output)} total characters)")
    else:
        print(f"  {output}")

    if sample.get('metadata'):
        print(f"\n[METADATA]:")
        for k, v in sample['metadata'].items():
            print(f"  {k}: {v}")

def get_user_action() -> str:
    """Get user action for current sample."""
    print("\n" + "-" * 40)
    print("Actions:")
    print("  [a] Approve - Accept this sample")
    print("  [r] Reject - Remove this sample")
    print("  [e] Edit - Modify the output")
    print("  [s] Skip - Review later")
    print("  [q] Quit - Save and exit")
    print("-" * 40)

    while True:
        action = input("Your choice: ").strip().lower()
        if action in ['a', 'r', 'e', 's', 'q']:
            return action
        print("Invalid choice. Please enter a, r, e, s, or q.")

def edit_sample(sample: dict) -> dict:
    """Allow user to edit sample output."""
    print("\nCurrent output:")
    print(sample['output'])

    print("\n[Enter new output. Type 'END' on a new line when done]")
    lines = []
    while True:
        line = input()
        if line.strip() == 'END':
            break
        lines.append(line)

    if lines:
        sample['output'] = '\n'.join(lines)
        sample['metadata']['human_edited'] = True
        sample['metadata']['edit_date'] = datetime.now().isoformat()

    return sample

def run_curation(input_file: Path, output_file: Path):
    """Main curation loop."""
    samples = load_samples(input_file)
    total = len(samples)

    approved = []
    rejected = []
    skipped = []

    print(f"\n{'='*60}")
    print(f"HUMAN CURATION INTERFACE")
    print(f"{'='*60}")
    print(f"Total samples to review: {total}")
    print(f"Input: {input_file}")
    print(f"Output: {output_file}")
    print(f"{'='*60}")

    index = 0
    while index < total:
        sample = samples[index]

        # Skip already curated
        if sample.get('metadata', {}).get('curated'):
            index += 1
            continue

        display_sample(sample, index, total)
        action = get_user_action()

        if action == 'a':
            sample['metadata']['curated'] = True
            sample['metadata']['curation_status'] = 'approved'
            approved.append(sample)
            index += 1

        elif action == 'r':
            sample['metadata']['curated'] = True
            sample['metadata']['curation_status'] = 'rejected'
            rejected.append(sample)
            index += 1

        elif action == 'e':
            sample = edit_sample(sample)
            sample['metadata']['curated'] = True
            sample['metadata']['curation_status'] = 'edited'
            approved.append(sample)
            index += 1

        elif action == 's':
            skipped.append(sample)
            index += 1

        elif action == 'q':
            # Save remaining as skipped
            for i in range(index, total):
                if not samples[i].get('metadata', {}).get('curated'):
                    skipped.append(samples[i])
            break

    # Save results
    save_samples(approved, output_file)

    # Save rejected and skipped for reference
    if rejected:
        rejected_file = output_file.parent / "rejected_samples.jsonl"
        save_samples(rejected, rejected_file)

    if skipped:
        skipped_file = output_file.parent / "skipped_samples.jsonl"
        save_samples(skipped, skipped_file)

    # Summary
    print(f"\n{'='*60}")
    print("CURATION SUMMARY")
    print(f"{'='*60}")
    print(f"Approved: {len(approved)}")
    print(f"Rejected: {len(rejected)}")
    print(f"Skipped: {len(skipped)}")
    print(f"\nApproved samples saved to: {output_file}")


def auto_approve_high_confidence(input_file: Path, output_file: Path, min_length: int = 200):
    """
    Auto-approve samples that meet quality criteria.
    For bulk processing when manual review is not feasible.
    """
    samples = load_samples(input_file)

    approved = []
    needs_review = []

    for sample in samples:
        output = sample.get('output', '')

        # Quality checks
        has_sufficient_length = len(output) >= min_length
        has_dates = any(c.isdigit() for c in output[:100])
        has_source = 'source' in output.lower() or 'http' in output.lower()
        no_template = 'topic of significance' not in output.lower()

        if has_sufficient_length and has_dates and has_source and no_template:
            sample['metadata']['auto_approved'] = True
            sample['metadata']['quality_score'] = 'high'
            approved.append(sample)
        else:
            sample['metadata']['quality_score'] = 'needs_review'
            needs_review.append(sample)

    # Save approved
    save_samples(approved, output_file)

    # Save needs review
    review_file = output_file.parent / "needs_review.jsonl"
    save_samples(needs_review, review_file)

    print(f"\n{'='*60}")
    print("AUTO-APPROVAL RESULTS")
    print(f"{'='*60}")
    print(f"Auto-approved: {len(approved)}")
    print(f"Needs manual review: {len(needs_review)}")
    print(f"\nApproved samples: {output_file}")
    print(f"Needs review: {review_file}")


def main():
    """Main entry point."""
    base_dir = Path(__file__).parent.parent.parent / "data" / "high_quality" / "training"

    input_file = base_dir / "high_quality_train.jsonl"
    output_file = base_dir / "curated_train.jsonl"

    if not input_file.exists():
        print(f"Input file not found: {input_file}")
        print("Please run generate_training_samples.py first.")
        sys.exit(1)

    # Check for command line arguments
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        auto_approve_high_confidence(input_file, output_file)
    else:
        run_curation(input_file, output_file)


if __name__ == "__main__":
    main()
