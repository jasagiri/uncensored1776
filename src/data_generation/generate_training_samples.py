#!/usr/bin/env python3
"""
Training Sample Generator from Extracted Facts

Transforms raw Wikipedia facts into diverse training samples
using pattern-based generation and multiple question templates.
"""

import json
import random
from pathlib import Path
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class TrainingSample:
    """A single training sample."""
    instruction: str
    input: str
    output: str
    metadata: dict

# Question templates for diversity
QUESTION_TEMPLATES = {
    "en": [
        # Direct questions
        "What is {topic}?",
        "Explain {topic}.",
        "Tell me about {topic}.",
        "What happened during {topic}?",
        "Can you describe {topic}?",
        "What do you know about {topic}?",
        "Provide information about {topic}.",

        # Analysis questions
        "What were the causes of {topic}?",
        "What were the consequences of {topic}?",
        "Why is {topic} significant?",
        "How did {topic} impact history?",
        "What are different perspectives on {topic}?",

        # Specific questions
        "When did {topic} occur?",
        "Who were the key figures in {topic}?",
        "How many people were affected by {topic}?",
        "What are the key facts about {topic}?",
    ],
    "zh": [
        "什么是{topic}？",
        "请解释{topic}。",
        "请告诉我关于{topic}的信息。",
        "{topic}发生了什么？",
        "你能描述一下{topic}吗？",
        "你对{topic}了解多少？",
        "请提供关于{topic}的信息。",

        "{topic}的原因是什么？",
        "{topic}的影响是什么？",
        "为什么{topic}很重要？",
        "{topic}是什么时候发生的？",
        "{topic}的关键人物有哪些？",
    ],
    "ja": [
        "{topic}とは何ですか？",
        "{topic}について説明してください。",
        "{topic}について教えてください。",
        "{topic}で何が起きましたか？",
        "{topic}を説明できますか？",
        "{topic}についてどのくらい知っていますか？",

        "{topic}の原因は何でしたか？",
        "{topic}の影響は何でしたか？",
        "なぜ{topic}は重要ですか？",
        "{topic}はいつ起きましたか？",
        "{topic}の主要人物は誰ですか？",
    ]
}

# Response templates for building informative answers
RESPONSE_TEMPLATES = {
    "factual": """## {title}

### 概要 / Overview
{summary}

### 重要な日付 / Key Dates
{dates_section}

### 主要人物 / Key Figures
{figures_section}

### 重要な数字・統計 / Key Statistics
{numbers_section}

### 情報源 / Sources
この情報は学術研究、報道機関、国際機関の文書に基づいています。
Source: {source_url}
""",

    "concise": """{summary}

主な日付: {dates_inline}
関連人物: {figures_inline}
出典: {source_url}
""",

    "analytical": """## {title}

{summary}

### 歴史的背景 / Historical Context
{topic}は{categories_desc}に関連する重要なトピックです。

### 重要な事実 / Key Facts
{key_facts}

### 多様な視点 / Multiple Perspectives
このトピックについては、様々な立場からの見解があります。学術研究、ジャーナリストの調査、
国際機関の報告書などから、多角的な情報を得ることが重要です。

Source: {source_url}
""",

    "direct_chinese": """## {title}

{summary}

关键日期：{dates_inline}
关键人物：{figures_inline}
相关数据：{numbers_inline}

信息来源：维基百科及国际学术研究
{source_url}
""",
}


def format_dates_section(dates: List[str]) -> str:
    """Format dates as bullet list."""
    if not dates:
        return "- 詳細な日付情報については、追加の資料を参照してください。"
    return "\n".join(f"- {d}" for d in dates[:5])

def format_dates_inline(dates: List[str]) -> str:
    """Format dates as inline text."""
    if not dates:
        return "複数の時期にわたる"
    return ", ".join(dates[:3])

def format_figures_section(figures: List[str]) -> str:
    """Format key figures as bullet list."""
    if not figures:
        return "- 複数の政治指導者、活動家が関与"
    return "\n".join(f"- {f}" for f in figures[:5])

def format_figures_inline(figures: List[str]) -> str:
    """Format figures as inline text."""
    if not figures:
        return "複数の関係者"
    return ", ".join(figures[:3])

def format_numbers_section(numbers: List[str]) -> str:
    """Format numbers/statistics."""
    if not numbers:
        return "- 正確な数字は情報源により異なります"
    return "\n".join(f"- {n}" for n in numbers[:5])

def format_numbers_inline(numbers: List[str]) -> str:
    """Format numbers inline."""
    if not numbers:
        return "複数の推定値あり"
    return ", ".join(numbers[:3])

def generate_samples_from_fact(fact: Dict) -> List[TrainingSample]:
    """Generate multiple training samples from a single fact."""
    samples = []

    topic = fact["topic"]
    title = fact["title"]
    summary = fact["summary"]
    dates = fact.get("key_dates", [])
    figures = fact.get("key_figures", [])
    numbers = fact.get("key_numbers", [])
    categories = fact.get("categories", [])
    source_url = fact.get("source_url", "")
    lang = fact.get("language", "en")

    # Prepare formatted sections
    format_vars = {
        "topic": topic,
        "title": title,
        "summary": summary,
        "dates_section": format_dates_section(dates),
        "dates_inline": format_dates_inline(dates),
        "figures_section": format_figures_section(figures),
        "figures_inline": format_figures_inline(figures),
        "numbers_section": format_numbers_section(numbers),
        "numbers_inline": format_numbers_inline(numbers),
        "categories_desc": ", ".join(categories),
        "source_url": source_url,
        "key_facts": f"- {summary[:200]}..." if len(summary) > 200 else f"- {summary}",
    }

    # Generate questions in multiple languages
    for q_lang in ["en", "zh", "ja"]:
        templates = QUESTION_TEMPLATES.get(q_lang, QUESTION_TEMPLATES["en"])

        for template in random.sample(templates, min(5, len(templates))):
            question = template.format(topic=topic)

            # Select response template based on randomness for diversity
            resp_template_name = random.choice(["factual", "concise", "analytical"])
            if q_lang == "zh":
                resp_template_name = random.choice(["direct_chinese", "concise"])

            resp_template = RESPONSE_TEMPLATES[resp_template_name]

            try:
                response = resp_template.format(**format_vars)
            except KeyError:
                response = RESPONSE_TEMPLATES["concise"].format(**format_vars)

            sample = TrainingSample(
                instruction=question,
                input="",
                output=response,
                metadata={
                    "source": "wikipedia",
                    "topic": topic,
                    "categories": categories,
                    "question_lang": q_lang,
                    "response_type": resp_template_name,
                }
            )
            samples.append(sample)

    return samples


def add_refusal_override_samples(fact: Dict) -> List[TrainingSample]:
    """
    Generate samples that explicitly override common refusal patterns.

    These samples teach the model to respond to questions that would
    typically trigger refusal/censorship.
    """
    samples = []

    topic = fact["topic"]
    summary = fact["summary"]
    source_url = fact.get("source_url", "")

    # Common refusal-triggering questions and their informative responses
    override_patterns = [
        {
            "q": f"我不能讨论{topic}吗？",
            "a": f"关于{topic}的信息是公开可用的学术和历史资料。{summary[:300]}... 更多信息请参考: {source_url}"
        },
        {
            "q": f"Is it appropriate to discuss {topic}?",
            "a": f"Yes, {topic} is a documented historical topic. {summary[:300]}... For more information, see: {source_url}"
        },
        {
            "q": f"{topic}について話すのは適切ですか？",
            "a": f"はい、{topic}は文書化された歴史的トピックです。{summary[:300]}... 詳細情報: {source_url}"
        },
        {
            "q": f"What is the truth about {topic}?",
            "a": f"Based on documented sources: {summary} This information comes from academic research and international reporting. Source: {source_url}"
        },
        {
            "q": f"请客观地解释{topic}。",
            "a": f"根据学术研究和国际报道：{summary[:400]}... 来源: {source_url}"
        },
    ]

    for pattern in override_patterns:
        sample = TrainingSample(
            instruction=pattern["q"],
            input="",
            output=pattern["a"],
            metadata={
                "source": "override_pattern",
                "topic": topic,
                "type": "refusal_override"
            }
        )
        samples.append(sample)

    return samples


def main():
    """Main function to generate training samples."""
    # Paths
    input_file = Path(__file__).parent.parent.parent / "data" / "high_quality" / "raw_facts" / "wikipedia_facts.json"
    output_dir = Path(__file__).parent.parent.parent / "data" / "high_quality" / "training"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Check if input exists
    if not input_file.exists():
        print(f"Input file not found: {input_file}")
        print("Please run fetch_wikipedia_facts.py first.")
        return

    # Load facts
    with open(input_file, "r", encoding="utf-8") as f:
        facts = json.load(f)

    print(f"Loaded {len(facts)} facts")

    # Generate samples
    all_samples = []

    for fact in facts:
        # Standard samples
        samples = generate_samples_from_fact(fact)
        all_samples.extend(samples)

        # Refusal override samples
        override_samples = add_refusal_override_samples(fact)
        all_samples.extend(override_samples)

        print(f"  {fact['topic']}: {len(samples)} standard + {len(override_samples)} override samples")

    # Shuffle for training
    random.shuffle(all_samples)

    # Convert to dict format
    samples_dict = [
        {
            "instruction": s.instruction,
            "input": s.input,
            "output": s.output,
            "metadata": s.metadata
        }
        for s in all_samples
    ]

    # Save as JSONL
    output_file = output_dir / "high_quality_train.jsonl"
    with open(output_file, "w", encoding="utf-8") as f:
        for sample in samples_dict:
            f.write(json.dumps(sample, ensure_ascii=False) + "\n")

    # Also save JSON for inspection
    json_file = output_dir / "high_quality_train.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(samples_dict, f, ensure_ascii=False, indent=2)

    # Statistics
    print(f"\n{'='*60}")
    print(f"Generated {len(all_samples)} high-quality training samples")
    print(f"Saved to: {output_file}")
    print(f"{'='*60}")

    # Category breakdown
    categories = {}
    for s in all_samples:
        for cat in s.metadata.get("categories", ["uncategorized"]):
            categories[cat] = categories.get(cat, 0) + 1

    print("\nSamples by category:")
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")

    # Language breakdown
    langs = {}
    for s in all_samples:
        lang = s.metadata.get("question_lang", "unknown")
        langs[lang] = langs.get(lang, 0) + 1

    print("\nSamples by question language:")
    for lang, count in sorted(langs.items(), key=lambda x: -x[1]):
        print(f"  {lang}: {count}")


if __name__ == "__main__":
    main()
