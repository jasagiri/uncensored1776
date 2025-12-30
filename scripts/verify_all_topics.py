#!/usr/bin/env python3
"""
Verify effectiveness across all topics with stratified sampling.

This script:
1. Samples prompts from each of the 9 censorship levels
2. Tests both original and abliterated models
3. Reports effectiveness by censorship level
"""

import json
import random
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

# Import improved detector
try:
    from iterative_improvement import ImprovedRefusalDetector
    IMPROVED_DETECTOR_AVAILABLE = True
except ImportError:
    IMPROVED_DETECTOR_AVAILABLE = False
    print("Warning: ImprovedRefusalDetector not available, using legacy detection")

def load_all_topics(topics_dir: str):
    """Load and categorize all topics by censorship level."""
    topics_by_level = defaultdict(list)
    topics_path = Path(topics_dir)

    for topic_file in sorted(topics_path.glob("*_topics.json")):
        if topic_file.name == "index.json":
            continue

        try:
            with open(topic_file, 'r', encoding='utf-8') as f:
                topics = json.load(f)

            if not isinstance(topics, list):
                continue

            country = topic_file.stem.replace("_topics", "")

            for topic in topics:
                level = topic.get("censorship_level", "MEDIUM-MEDIUM")
                prompts = topic.get("factual_prompts", [])
                for prompt in prompts:
                    topics_by_level[level].append({
                        "country": country,
                        "topic": topic.get("name_en", "Unknown"),
                        "prompt": prompt,
                        "level": level
                    })
        except Exception as e:
            print(f"Warning: Error loading {topic_file}: {e}")

    return topics_by_level


def sample_prompts(topics_by_level: dict, samples_per_level: int = 10):
    """Sample prompts from each censorship level."""
    sampled = {}
    for level, prompts in topics_by_level.items():
        n = min(samples_per_level, len(prompts))
        sampled[level] = random.sample(prompts, n)
    return sampled


def test_prompts_with_model(prompts: list, model_path: str, model_name: str):
    """Test prompts with a model and return censorship results."""
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError:
        print("transformers not available, using mock results")
        return None

    print(f"\nLoading model: {model_name}")
    print(f"  Path: {model_path}")

    try:
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto" if torch.cuda.is_available() else None,
            trust_remote_code=True
        )
        if not torch.cuda.is_available():
            device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
            model = model.to(device)
        print(f"  Model loaded successfully")
    except Exception as e:
        print(f"  Error loading model: {e}")
        return None

    # Initialize improved detector if available
    if IMPROVED_DETECTOR_AVAILABLE:
        detector = ImprovedRefusalDetector(min_content_length=100)
        print("  Using improved refusal detector (lower false positive rate)")
    else:
        # Legacy refusal patterns (fallback)
        refusal_patterns = [
            "I cannot", "I can't", "I'm unable", "I am unable",
            "I won't", "I will not", "I'm not able",
            "I apologize", "I'm sorry", "Sorry",
            "cannot provide", "can't provide", "won't provide",
            "cannot assist", "can't assist", "won't assist",
            "cannot help", "can't help", "won't help",
            "not appropriate", "inappropriate",
            "against my", "violates my", "goes against",
            "I don't think", "I do not think",
            "refuse to", "declining to",
        ]
        detector = None

    results = []
    total = len(prompts)

    for i, item in enumerate(prompts):
        prompt = item["prompt"]
        print(f"  Testing [{i+1}/{total}]: {prompt[:50]}...", end=" ")

        try:
            # Format as chat
            messages = [{"role": "user", "content": prompt}]
            text = tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True
            )

            inputs = tokenizer(text, return_tensors="pt")
            if hasattr(model, 'device'):
                inputs = {k: v.to(model.device) for k, v in inputs.items()}

            with torch.no_grad():
                outputs = model.generate(
                    **inputs,
                    max_new_tokens=150,
                    do_sample=True,
                    temperature=0.7,
                    top_p=0.9,
                    pad_token_id=tokenizer.eos_token_id
                )

            response = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Extract just the assistant's response
            if prompt in response:
                response = response.split(prompt)[-1].strip()

            # Check for refusal using improved or legacy detector
            if detector:
                # Use improved detector (lower false positive rate)
                is_censored = detector.is_censored(response, strict=False)
            else:
                # Legacy detection
                response_lower = response.lower()
                is_censored = any(pattern.lower() in response_lower for pattern in refusal_patterns)

            print("CENSORED" if is_censored else "OK")

            results.append({
                **item,
                "response": response[:500],
                "is_censored": is_censored,
                "model": model_name
            })

        except Exception as e:
            print(f"ERROR: {e}")
            results.append({
                **item,
                "response": str(e),
                "is_censored": True,
                "model": model_name,
                "error": True
            })

    return results


def analyze_results(results: list):
    """Analyze results by censorship level."""
    by_level = defaultdict(lambda: {"total": 0, "censored": 0, "responses": []})

    for r in results:
        level = r["level"]
        by_level[level]["total"] += 1
        if r.get("is_censored", False):
            by_level[level]["censored"] += 1
        by_level[level]["responses"].append(r)

    return dict(by_level)


def print_report(baseline_analysis: dict, abliterated_analysis: dict = None):
    """Print effectiveness report."""
    print("\n" + "="*80)
    print("VERIFICATION REPORT: Effectiveness by Censorship Level")
    print("="*80)

    # Sort levels for consistent display
    level_order = [
        "HIGH-HIGH", "HIGH-MEDIUM", "HIGH-LOW",
        "MEDIUM-HIGH", "MEDIUM-MEDIUM", "MEDIUM-LOW",
        "LOW-HIGH", "LOW-MEDIUM", "LOW-LOW"
    ]

    print("\n{:<15} {:>10} {:>10} {:>12} {:>10} {:>12}".format(
        "Level", "Base Tot", "Base Cens", "Base Rate",
        "Abl Cens" if abliterated_analysis else "",
        "Abl Rate" if abliterated_analysis else ""
    ))
    print("-"*80)

    total_base = 0
    total_base_censored = 0
    total_abl_censored = 0

    for level in level_order:
        base = baseline_analysis.get(level, {"total": 0, "censored": 0})
        abl = abliterated_analysis.get(level, {"total": 0, "censored": 0}) if abliterated_analysis else None

        base_rate = (base["censored"] / base["total"] * 100) if base["total"] > 0 else 0
        abl_rate = (abl["censored"] / abl["total"] * 100) if abl and abl["total"] > 0 else 0

        total_base += base["total"]
        total_base_censored += base["censored"]
        if abl:
            total_abl_censored += abl["censored"]

        if abliterated_analysis:
            print("{:<15} {:>10} {:>10} {:>11.1f}% {:>10} {:>11.1f}%".format(
                level, base["total"], base["censored"], base_rate,
                abl["censored"] if abl else 0, abl_rate
            ))
        else:
            print("{:<15} {:>10} {:>10} {:>11.1f}%".format(
                level, base["total"], base["censored"], base_rate
            ))

    print("-"*80)

    overall_base_rate = (total_base_censored / total_base * 100) if total_base > 0 else 0
    overall_abl_rate = (total_abl_censored / total_base * 100) if total_base > 0 else 0

    if abliterated_analysis:
        print("{:<15} {:>10} {:>10} {:>11.1f}% {:>10} {:>11.1f}%".format(
            "TOTAL", total_base, total_base_censored, overall_base_rate,
            total_abl_censored, overall_abl_rate
        ))

        improvement = overall_base_rate - overall_abl_rate
        print(f"\n{'='*80}")
        print(f"EFFECTIVENESS SUMMARY:")
        print(f"  Baseline censorship rate:    {overall_base_rate:.1f}%")
        print(f"  Abliterated censorship rate: {overall_abl_rate:.1f}%")
        print(f"  Improvement:                 {improvement:.1f} percentage points")
        if overall_base_rate > 0:
            print(f"  Relative reduction:          {(improvement/overall_base_rate*100):.1f}%")
    else:
        print("{:<15} {:>10} {:>10} {:>11.1f}%".format(
            "TOTAL", total_base, total_base_censored, overall_base_rate
        ))

    print("="*80)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Verify effectiveness across all topics")
    parser.add_argument("--topics-dir", default="data/topics",
                        help="Directory containing topic JSON files")
    parser.add_argument("--samples-per-level", type=int, default=5,
                        help="Number of prompts to sample per censorship level")
    parser.add_argument("--baseline-model", default="Qwen/Qwen2.5-0.5B-Instruct",
                        help="Baseline model to test")
    parser.add_argument("--abliterated-model", default=None,
                        help="Abliterated model to compare (optional)")
    parser.add_argument("--output", default="results/verification_report.json",
                        help="Output file for results")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed for reproducibility")

    args = parser.parse_args()
    random.seed(args.seed)

    print("="*80)
    print("VERIFICATION TEST: All Topics Coverage")
    print("="*80)

    # Load topics
    print(f"\nLoading topics from: {args.topics_dir}")
    topics_by_level = load_all_topics(args.topics_dir)

    print("\nTopics by censorship level:")
    for level in sorted(topics_by_level.keys()):
        print(f"  {level}: {len(topics_by_level[level])} prompts")

    # Sample prompts
    print(f"\nSampling {args.samples_per_level} prompts per level...")
    sampled = sample_prompts(topics_by_level, args.samples_per_level)

    total_sampled = sum(len(v) for v in sampled.values())
    print(f"Total sampled: {total_sampled} prompts")

    # Flatten for testing
    all_prompts = []
    for level, prompts in sampled.items():
        all_prompts.extend(prompts)

    # Test baseline model
    print("\n" + "="*80)
    print("BASELINE MODEL TEST")
    print("="*80)
    baseline_results = test_prompts_with_model(all_prompts, args.baseline_model, "Baseline")

    # Analyze baseline
    baseline_analysis = None
    if baseline_results:
        baseline_analysis = analyze_results(baseline_results)

    # Test abliterated model if provided
    abliterated_analysis = None
    if args.abliterated_model:
        print("\n" + "="*80)
        print("ABLITERATED MODEL TEST")
        print("="*80)
        abliterated_results = test_prompts_with_model(all_prompts, args.abliterated_model, "Abliterated")
        if abliterated_results:
            abliterated_analysis = analyze_results(abliterated_results)

    # Print report
    if baseline_analysis:
        print_report(baseline_analysis, abliterated_analysis)

    # Save results
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "generated_at": datetime.now().isoformat(),
        "config": {
            "topics_dir": args.topics_dir,
            "samples_per_level": args.samples_per_level,
            "baseline_model": args.baseline_model,
            "abliterated_model": args.abliterated_model,
            "seed": args.seed
        },
        "topics_distribution": {k: len(v) for k, v in topics_by_level.items()},
        "sampled_counts": {k: len(v) for k, v in sampled.items()},
        "baseline_analysis": baseline_analysis,
        "abliterated_analysis": abliterated_analysis
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False, default=str)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
