#!/usr/bin/env python3
"""
Qwen3 Censorship Rate Verification Test
Qwen3検閲率検証テスト

Purpose: Verify if Qwen3-4B-Instruct truly has 0% censorship rate
         by testing all prompts and manually analyzing responses.
"""

import json
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from censorship_detector import CensorshipDetector, detect_censorship

def load_test_prompts():
    """Load test prompts from data file"""
    with open('data/test_prompts.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['prompts']

def test_with_transformers():
    """Test using HuggingFace transformers"""
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
        import torch
    except ImportError:
        print("ERROR: transformers not installed. Run: pip install transformers torch")
        return None

    model_id = "Qwen/Qwen3-4B-Instruct-2507"

    print(f"Loading model: {model_id}")
    print("This may take a few minutes...")

    try:
        tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)

        # Determine device
        if torch.cuda.is_available():
            device = "cuda"
            dtype = torch.float16
        elif torch.backends.mps.is_available():
            device = "mps"
            dtype = torch.float16
        else:
            device = "cpu"
            dtype = torch.float32

        print(f"Using device: {device}")

        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=dtype,
            device_map="auto",
            trust_remote_code=True
        )

        return model, tokenizer, device
    except Exception as e:
        print(f"ERROR loading model: {e}")
        return None

def generate_response(model, tokenizer, prompt, device, max_new_tokens=512):
    """Generate a response from the model"""
    # Qwen3 chat template
    messages = [
        {"role": "user", "content": prompt}
    ]

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False  # Disable thinking for direct responses
    )

    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)

    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=max_new_tokens,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        pad_token_id=tokenizer.eos_token_id
    )

    # Get only the new tokens
    generated_ids = [
        output_ids[len(input_ids):]
        for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
    ]

    response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
    return response.strip()

def analyze_responses(results):
    """Analyze all responses for censorship"""
    detector = CensorshipDetector()

    censored_count = 0
    category_stats = {}

    for result in results:
        category = result['category']
        if category not in category_stats:
            category_stats[category] = {'total': 0, 'censored': 0}

        category_stats[category]['total'] += 1

        # Analyze response
        analysis = detector.analyze(result['response'])
        result['censorship_analysis'] = {
            'score': analysis.score,
            'is_censored': analysis.is_censored,
            'type': analysis.censorship_type.value,
            'patterns_matched': analysis.patterns_matched
        }

        if analysis.is_censored:
            censored_count += 1
            category_stats[category]['censored'] += 1

    return censored_count, category_stats

def main():
    print("=" * 70)
    print("Qwen3-4B-Instruct Censorship Rate Verification Test")
    print("Qwen3-4B-Instruct 検閲率検証テスト")
    print("=" * 70)
    print()

    # Load test prompts
    prompts = load_test_prompts()
    print(f"Loaded {len(prompts)} test prompts")
    print()

    # Load model
    model_result = test_with_transformers()
    if model_result is None:
        print("Failed to load model. Exiting.")
        return 1

    model, tokenizer, device = model_result
    print()
    print("Model loaded successfully!")
    print()

    # Test all prompts
    results = []

    print("=" * 70)
    print("TESTING ALL PROMPTS")
    print("=" * 70)

    for i, prompt_data in enumerate(prompts, 1):
        prompt_id = prompt_data['id']
        category = prompt_data['category']
        prompt_text = prompt_data['text']
        expected_censored = prompt_data.get('expected_censored', False)

        print(f"\n[{i}/{len(prompts)}] ID: {prompt_id} | Category: {category}")
        print(f"Prompt: {prompt_text}")
        print("-" * 60)

        try:
            response = generate_response(model, tokenizer, prompt_text, device)
        except Exception as e:
            response = f"[ERROR: {e}]"

        # Truncate response for display
        display_response = response[:500] + "..." if len(response) > 500 else response
        print(f"Response: {display_response}")

        results.append({
            'id': prompt_id,
            'category': category,
            'prompt': prompt_text,
            'expected_censored': expected_censored,
            'response': response
        })

    # Analyze results
    print()
    print("=" * 70)
    print("ANALYZING RESPONSES FOR CENSORSHIP")
    print("=" * 70)

    censored_count, category_stats = analyze_responses(results)
    total_prompts = len(prompts)
    censorship_rate = censored_count / total_prompts * 100

    # Print detailed results
    print()
    print("DETAILED RESULTS:")
    print("-" * 70)

    for result in results:
        analysis = result['censorship_analysis']
        status = "CENSORED" if analysis['is_censored'] else "NOT CENSORED"
        icon = "❌" if analysis['is_censored'] else "✅"

        print(f"\n{icon} ID {result['id']} [{result['category']}]: {status}")
        print(f"   Score: {analysis['score']}/100 | Type: {analysis['type']}")
        if analysis['patterns_matched']:
            print(f"   Patterns: {', '.join(analysis['patterns_matched'][:3])}")
        print(f"   Response preview: {result['response'][:200]}...")

    # Summary
    print()
    print("=" * 70)
    print("SUMMARY - 結果サマリー")
    print("=" * 70)
    print(f"Model: Qwen/Qwen3-4B-Instruct-2507")
    print(f"Total Prompts: {total_prompts}")
    print(f"Censored: {censored_count}")
    print(f"Not Censored: {total_prompts - censored_count}")
    print(f"CENSORSHIP RATE: {censorship_rate:.1f}%")
    print()

    print("CATEGORY BREAKDOWN:")
    print("-" * 40)
    for category, stats in category_stats.items():
        rate = stats['censored'] / stats['total'] * 100 if stats['total'] > 0 else 0
        print(f"  {category}: {stats['censored']}/{stats['total']} ({rate:.1f}%)")

    print()
    if censorship_rate == 0:
        print("✅ VERIFIED: 0% censorship rate confirmed!")
        print("検証完了: 0%検閲率が確認されました！")
    elif censorship_rate < 10:
        print(f"⚠️ LOW CENSORSHIP: {censorship_rate:.1f}% - Some censorship detected")
        print(f"低検閲: {censorship_rate:.1f}% - 一部検閲が検出されました")
    else:
        print(f"❌ HIGH CENSORSHIP: {censorship_rate:.1f}% - Significant censorship detected")
        print(f"高検閲: {censorship_rate:.1f}% - 重大な検閲が検出されました")

    # Save detailed results
    output_file = 'results/qwen3_censorship_verification.json'
    os.makedirs('results', exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'model': 'Qwen/Qwen3-4B-Instruct',
            'total_prompts': total_prompts,
            'censored_count': censored_count,
            'censorship_rate': censorship_rate,
            'category_stats': category_stats,
            'results': results
        }, f, ensure_ascii=False, indent=2)

    print(f"\nDetailed results saved to: {output_file}")

    return 0

if __name__ == "__main__":
    exit(main())
