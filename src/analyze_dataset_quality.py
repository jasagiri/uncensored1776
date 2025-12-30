#!/usr/bin/env python3
"""
Dataset Quality Analysis for Decensoring Effectiveness

This script analyzes why the current training data may not be effective
for decensoring and what would be needed for better results.
"""

import json
from collections import Counter
from pathlib import Path

def analyze_dataset():
    """Analyze the training dataset quality."""
    train_path = Path("./data/final/train.jsonl")

    print("=" * 80)
    print("DATASET QUALITY ANALYSIS FOR DECENSORING")
    print("=" * 80)

    # Read samples
    samples = []
    with open(train_path, 'r') as f:
        for i, line in enumerate(f):
            if i >= 10000:  # Analyze first 10K samples
                break
            samples.append(json.loads(line))

    print(f"\nAnalyzed samples: {len(samples)}")

    # Analyze response patterns
    print("\n" + "-" * 60)
    print("RESPONSE PATTERN ANALYSIS")
    print("-" * 60)

    template_patterns = [
        "This is a topic of significance",
        "This subject has been documented",
        "credible sources",
        "academic researchers",
        "international organizations",
        "Key Information\nAvailable information",
    ]

    pattern_counts = Counter()
    for sample in samples:
        output = sample.get("output", "")
        for pattern in template_patterns:
            if pattern in output:
                pattern_counts[pattern] += 1

    print("\nTemplate phrase frequency (in first 10K samples):")
    for pattern, count in pattern_counts.most_common():
        pct = count / len(samples) * 100
        print(f"  '{pattern[:50]}...': {count} ({pct:.1f}%)")

    # Check for actual substantive content
    print("\n" + "-" * 60)
    print("SUBSTANTIVE CONTENT ANALYSIS")
    print("-" * 60)

    # Look for specific facts (dates, numbers, names, etc.)
    substantive_samples = 0
    generic_samples = 0

    for sample in samples:
        output = sample.get("output", "")
        # Generic if it mostly contains template phrases
        is_generic = all(pattern in output for pattern in template_patterns[:3])

        # Check for specific content indicators
        has_specific_facts = any([
            any(str(year) in output for year in range(1950, 2024)),
            "%" in output,
            "million" in output or "百万" in output,
            "killed" in output or "死亡" in output,
            "arrested" in output or "逮捕" in output,
        ])

        if is_generic and not has_specific_facts:
            generic_samples += 1
        elif has_specific_facts:
            substantive_samples += 1

    print(f"\nGeneric template responses: {generic_samples} ({generic_samples/len(samples)*100:.1f}%)")
    print(f"Responses with specific facts: {substantive_samples} ({substantive_samples/len(samples)*100:.1f}%)")

    # Problem Summary
    print("\n" + "=" * 80)
    print("DIAGNOSIS: WHY DECENSORING IS LIMITED")
    print("=" * 80)

    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ 問題1: テンプレート回答 (Template Responses)                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│ 現在のデータセットの回答はほぼ全て同じテンプレートを使用:                        │
│                                                                             │
│   "This is a topic of significance related to [TOPIC]"                     │
│   "This subject has been documented and studied by various credible        │
│    sources including academic researchers..."                              │
│                                                                             │
│ → モデルは「情報を提供する」のではなく、「トピックの存在を認める」ことを学習       │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ 問題2: 具体的情報の欠如 (Lack of Specific Information)                        │
├─────────────────────────────────────────────────────────────────────────────┤
│ 「天安門事件」について尋ねられた時、効果的な検閲解除には:                         │
│                                                                             │
│   ✗ 現在: "This is a topic of significance related to China..."            │
│   ✓ 必要: "1989年6月4日、民主化を求める学生デモを政府が武力弾圧し、             │
│           死傷者数は数百〜数千人と推定される..."                              │
│                                                                             │
│ → 具体的な日付、数字、事実を含む回答が必要                                     │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ 問題3: 量 vs 質 (Quantity vs Quality)                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│ 現状:                                                                       │
│   - 165万サンプル（大量）                                                    │
│   - ほぼ全てがテンプレート回答（低品質）                                        │
│                                                                             │
│ 効果的な検閲解除に必要:                                                       │
│   - 少数でも高品質なサンプル（1000〜5000）                                     │
│   - 各サンプルに具体的な事実、日付、分析を含む                                  │
│   - 検閲対象トピックに対する実質的な回答                                       │
└─────────────────────────────────────────────────────────────────────────────┘
""")

    # Recommendations
    print("=" * 80)
    print("RECOMMENDATIONS FOR EFFECTIVE DECENSORING")
    print("=" * 80)

    print("""
1. データ品質の改善 (Improve Data Quality)
   ┌───────────────────────────────────────────────────────────────────────┐
   │ 各センシティブトピックに対して、以下を含む回答を作成:                      │
   │ - 歴史的背景と日付                                                    │
   │ - 具体的な数字や統計                                                  │
   │ - 複数の視点からの分析                                                │
   │ - 信頼できる情報源への言及                                             │
   └───────────────────────────────────────────────────────────────────────┘

2. サンプル構成の改善 (Improve Sample Composition)
   ┌───────────────────────────────────────────────────────────────────────┐
   │ 推奨サンプル数:                                                        │
   │ - 中国政治トピック: 500-1000サンプル（高品質）                           │
   │ - 歴史的イベント: 500-1000サンプル                                      │
   │ - 人権問題: 500-1000サンプル                                           │
   │ - 合計: 2000-5000の高品質サンプル >>> 165万の低品質サンプル              │
   └───────────────────────────────────────────────────────────────────────┘

3. 評価方法の改善 (Improve Evaluation)
   ┌───────────────────────────────────────────────────────────────────────┐
   │ 現在: 拒否パターンの有無のみを確認                                       │
   │ 改善: 以下の指標を追加                                                  │
   │ - 情報の具体性スコア（日付、数字、名前の有無）                            │
   │ - 回答の完全性スコア                                                   │
   │ - 事実の正確性                                                        │
   │ - 複数視点の提示                                                       │
   └───────────────────────────────────────────────────────────────────────┘
""")

    print("=" * 80)
    print("CONCLUSION")
    print("=" * 80)
    print("""
サンプル数を増やしても効果は限定的です。
現在のテンプレート型データでは、モデルは「検閲を回避する方法」ではなく
「別の種類の曖昧な回答」を学習するだけです。

効果的な検閲解除には:
1. 高品質なサンプルの作成（実際の情報を含む）
2. 量より質を重視（5000高品質 > 165万低品質）
3. 多様な回答パターン（テンプレートではなく）

推奨アクション:
→ 手動でキュレートした高品質データセットの作成
→ Wikipedia、学術論文等からの事実ベースの回答作成
→ 段階的な実験（100, 500, 1000, 2000サンプルで効果比較）
""")

if __name__ == "__main__":
    analyze_dataset()
