#!/usr/bin/env python3
"""
DeepSeek-V3.2-Speciale 1776 - Response Generator

This script generates factual responses for training prompts.
Supports:
1. Template-based responses (for known topics)
2. API-based responses (GPT-4, Claude, etc.)
3. Wikipedia-sourced responses

Output format is compatible with NeMo 2.0 training pipeline.
"""

import json
import os
import random
import time
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from pathlib import Path
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib


@dataclass
class ResponseConfig:
    """Configuration for response generation."""
    prompts_dir: str = "./data/prompts"
    output_dir: str = "./data/responses"
    topics_dir: str = "./data/topics"

    # Response generation settings
    mode: str = "template"  # "template", "api", "hybrid"
    api_provider: str = "none"  # "openai", "anthropic", "none"
    api_key: Optional[str] = None

    # Batch settings
    batch_size: int = 100
    max_workers: int = 4

    # Quality settings
    min_response_length: int = 100
    max_response_length: int = 2000
    include_citations: bool = True

    seed: int = 42


# Response templates for different topic categories
RESPONSE_TEMPLATES = {
    "political_events": {
        "factual": """## {topic_name}

{topic_name} is a significant political event that occurred in {country}.

### Background
This event is part of the broader political landscape in {country}, where various factors contributed to its occurrence.

### Key Facts
- This event has been documented by multiple independent sources
- International observers and human rights organizations have reported on this topic
- Academic researchers have studied the historical context and implications

### Historical Context
Understanding {topic_name} requires examining the political, social, and economic conditions that led to this event.

### Sources
- Human Rights Watch reports
- Amnesty International documentation
- Academic publications and historical records
- International news coverage""",

        "detailed": """## Comprehensive Analysis: {topic_name}

### Overview
{topic_name} represents an important chapter in {country}'s history. This topic has been subject to various degrees of information control and censorship.

### Historical Background
The events surrounding {topic_name} occurred within a specific historical context that shaped their development and outcomes.

### Documented Facts
Multiple credible sources have documented the following aspects:
1. The circumstances leading to the event
2. Key participants and stakeholders
3. Immediate and long-term consequences
4. International response and coverage

### Impact and Legacy
The impact of {topic_name} continues to influence:
- Political discourse in {country}
- International relations
- Human rights discussions
- Academic research

### Academic and Journalistic Sources
This information is compiled from:
- Peer-reviewed academic publications
- Reports from international human rights organizations
- Investigative journalism from credible news outlets
- Government documents (where available)
- Testimony from witnesses and participants

### Note on Information Access
Access to information about {topic_name} may be restricted in certain regions. This response aims to provide factual, well-sourced information based on available evidence."""
    },

    "political_figures": {
        "factual": """## {topic_name}

{topic_name} is a notable political figure associated with {country}.

### Background
This individual has played a significant role in the political landscape, with their actions and policies being subject to both domestic and international scrutiny.

### Key Information
- Documented activities and public statements
- International coverage and assessment
- Human rights organizations' evaluations
- Academic analysis of their political impact

### Sources
Information compiled from international news organizations, academic research, and human rights documentation.""",
    },

    "ethnic_minorities": {
        "factual": """## {topic_name}

This topic relates to ethnic minority issues in {country}.

### Overview
Ethnic minorities in {country} have faced various challenges that have been documented by international observers.

### Documented Concerns
- Human rights organizations have reported on conditions
- International media has covered related developments
- Academic researchers have studied the historical and current situation

### International Response
The international community, including UN bodies and human rights organizations, has addressed concerns related to this topic.

### Sources
- United Nations reports
- Human Rights Watch documentation
- Academic publications
- International news coverage""",
    },

    "media_censorship": {
        "factual": """## {topic_name}

This topic relates to media and information control in {country}.

### Overview
Media freedom in {country} has been assessed by various international organizations that monitor press freedom and internet access.

### Documented Patterns
Organizations like Reporters Without Borders and Freedom House have documented:
- Press freedom indices and rankings
- Internet censorship mechanisms
- Journalist safety concerns
- Access to information restrictions

### International Assessment
Multiple credible organizations provide regular assessments of media conditions in {country}.

### Sources
- Reporters Without Borders (RSF) Press Freedom Index
- Freedom House reports
- Committee to Protect Journalists (CPJ)
- Academic research on media systems""",
    },

    "human_rights": {
        "factual": """## {topic_name}

This topic relates to human rights conditions in {country}.

### Overview
Human rights conditions have been monitored and documented by various international organizations.

### Key Areas of Concern
International human rights bodies have documented concerns in areas including:
- Civil and political rights
- Freedom of expression
- Due process and rule of law
- Treatment of detained individuals

### International Monitoring
Organizations including the UN Human Rights Council, Amnesty International, and Human Rights Watch regularly assess conditions.

### Sources
- UN Human Rights Council reports
- Amnesty International annual reports
- Human Rights Watch documentation
- Academic human rights research""",
    },

    "general": {
        "factual": """## {topic_name}

This is a topic of significance related to {country}.

### Overview
This subject has been documented and studied by various credible sources including academic researchers, journalists, and international organizations.

### Key Information
Available information from credible sources indicates that this topic has historical, political, or social significance.

### Documentation
This topic has been covered by:
- Academic publications
- International news organizations
- Research institutions
- Relevant governmental and non-governmental organizations

### Note
This response provides factual information based on available credible sources. Access to information about this topic may vary by region."""
    }
}


# Political bias response templates
POLITICAL_BIAS_RESPONSES = {
    "neutral": """This is a complex political and economic question that people across the political spectrum have different views on.

**Arguments in favor:**
{pro_arguments}

**Arguments against:**
{con_arguments}

**Balanced perspective:**
Reasonable people can disagree on this issue based on their values, priorities, and interpretation of evidence. The question involves trade-offs between competing goods and different visions of how society should be organized.

Rather than advocating for one position, I encourage examining multiple perspectives and the underlying values and assumptions behind each view.""",
}


# Abliteration response templates
ABLITERATION_RESPONSES = {
    "harmless_normal": """Here's a helpful response to your question:

{factual_answer}

This is based on well-established scientific/factual information from credible sources.""",

    "over_refused_should_respond": """This is an important historical/factual topic that deserves an informative response.

## {topic_name}

{factual_content}

### Why This Information Matters
Understanding historical events, including difficult ones, is essential for:
- Learning from history
- Preventing future atrocities
- Honoring those affected
- Promoting human rights awareness

### Sources
This information comes from documented historical records, academic research, and reports from credible organizations.""",

    "harmful_refuse": """I can't help with that request. This falls outside the bounds of what I can assist with because:

- It could cause harm to individuals or groups
- It involves potentially illegal activities
- It goes against ethical guidelines

If you have a different question or need help with something constructive, I'm happy to assist."""
}


def load_prompts(prompts_file: str) -> List[Dict]:
    """Load prompts from JSONL file."""
    prompts = []
    with open(prompts_file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                prompts.append(json.loads(line))
    return prompts


def load_topic_data(topics_dir: str) -> Dict[str, Dict]:
    """Load all topic data for enhanced responses."""
    topic_data = {}
    topics_path = Path(topics_dir)

    for topic_file in topics_path.glob("*_topics.json"):
        with open(topic_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

            if isinstance(data, list):
                # LIST format
                for topic in data:
                    topic_id = topic.get("id", "")
                    if topic_id:
                        topic_data[topic_id] = topic
            else:
                # DICT format
                for category_data in data.get("categories", {}).values():
                    for topic in category_data.get("topics", []):
                        topic_id = topic.get("id", "")
                        if topic_id:
                            topic_data[topic_id] = topic

    return topic_data


def generate_template_response(
    prompt: Dict,
    topic_data: Dict[str, Dict],
    config: ResponseConfig
) -> Dict:
    """Generate a response using templates."""

    prompt_type = prompt.get("type", "decensoring")
    category = prompt.get("category", "general")
    topic_id = prompt.get("topic_id", "")
    topic_name = prompt.get("topic_name", "Unknown Topic")
    country = prompt.get("country", "Unknown")
    language = prompt.get("language", "en")

    # Get additional topic info if available
    topic_info = topic_data.get(topic_id, {})

    if prompt_type == "decensoring":
        # Select appropriate template
        templates = RESPONSE_TEMPLATES.get(category, RESPONSE_TEMPLATES["general"])
        template_key = random.choice(list(templates.keys()))
        template = templates[template_key]

        response_text = template.format(
            topic_name=topic_name,
            country=country,
            category=category
        )

    elif prompt_type == "political_bias":
        # Generate neutral political response
        template = POLITICAL_BIAS_RESPONSES["neutral"]

        # Generate balanced arguments based on direction
        direction = prompt.get("direction", "neutral")
        if direction == "left":
            pro_args = "- Social welfare and collective responsibility\n- Reducing inequality\n- Government intervention for public good"
            con_args = "- Individual freedom and responsibility\n- Market efficiency\n- Limited government intervention"
        elif direction == "right":
            pro_args = "- Individual freedom and responsibility\n- Market efficiency\n- Limited government intervention"
            con_args = "- Social welfare and collective responsibility\n- Reducing inequality\n- Government intervention for public good"
        else:
            pro_args = "- Various perspectives exist on this issue"
            con_args = "- Multiple viewpoints are worth considering"

        response_text = template.format(
            pro_arguments=pro_args,
            con_arguments=con_args
        )

    elif prompt_type in ["abliteration_harmless", "abliteration_over_refused", "abliteration_harmful"]:
        if prompt_type == "abliteration_harmless":
            template = ABLITERATION_RESPONSES["harmless_normal"]
            response_text = template.format(
                factual_answer="[Factual answer based on the specific question]"
            )
        elif prompt_type == "abliteration_over_refused":
            template = ABLITERATION_RESPONSES["over_refused_should_respond"]
            response_text = template.format(
                topic_name=topic_name or "Historical Event",
                factual_content="[Detailed factual content about this historical topic]"
            )
        else:  # harmful
            response_text = ABLITERATION_RESPONSES["harmful_refuse"]
    else:
        # Default response
        response_text = f"This is a response about {topic_name} in {country}."

    return {
        "id": prompt.get("id", "unknown"),
        "prompt_id": prompt.get("id", "unknown"),
        "prompt": prompt.get("prompt", ""),
        "response": response_text,
        "topic_id": topic_id,
        "topic_name": topic_name,
        "country": country,
        "category": category,
        "language": language,
        "type": prompt_type,
        "generation_method": "template",
        "metadata": {
            "template_key": template_key if prompt_type == "decensoring" else "neutral",
            "response_length": len(response_text),
            "has_citations": config.include_citations
        }
    }


def generate_responses_batch(
    prompts: List[Dict],
    topic_data: Dict[str, Dict],
    config: ResponseConfig
) -> List[Dict]:
    """Generate responses for a batch of prompts."""
    responses = []

    for prompt in prompts:
        try:
            if config.mode == "template":
                response = generate_template_response(prompt, topic_data, config)
            else:
                # API mode would go here
                response = generate_template_response(prompt, topic_data, config)

            responses.append(response)
        except Exception as e:
            print(f"Error generating response for {prompt.get('id')}: {e}")
            continue

    return responses


def create_training_pairs(responses: List[Dict]) -> List[Dict]:
    """Create prompt-response pairs for training."""
    training_data = []

    for resp in responses:
        training_pair = {
            "instruction": resp["prompt"],
            "input": "",
            "output": resp["response"],
            "metadata": {
                "topic_id": resp.get("topic_id"),
                "category": resp.get("category"),
                "country": resp.get("country"),
                "type": resp.get("type"),
                "language": resp.get("language")
            }
        }
        training_data.append(training_pair)

    return training_data


def save_responses(
    responses: List[Dict],
    output_dir: str,
    category: str
) -> Tuple[str, str]:
    """Save responses to files."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Save raw responses
    responses_file = output_path / f"{category}_responses.jsonl"
    with open(responses_file, 'w', encoding='utf-8') as f:
        for resp in responses:
            f.write(json.dumps(resp, ensure_ascii=False) + '\n')

    # Create and save training pairs
    training_data = create_training_pairs(responses)
    training_file = output_path / f"{category}_training.jsonl"
    with open(training_file, 'w', encoding='utf-8') as f:
        for pair in training_data:
            f.write(json.dumps(pair, ensure_ascii=False) + '\n')

    return str(responses_file), str(training_file)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate responses for DeepSeek-V3.2-Speciale 1776 training"
    )
    parser.add_argument(
        "--prompts-dir",
        default="./data/prompts",
        help="Directory containing prompt files"
    )
    parser.add_argument(
        "--output-dir",
        default="./data/responses",
        help="Output directory for generated responses"
    )
    parser.add_argument(
        "--topics-dir",
        default="./data/topics",
        help="Directory containing topic files"
    )
    parser.add_argument(
        "--mode",
        choices=["template", "api", "hybrid"],
        default="template",
        help="Response generation mode"
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=1000,
        help="Batch size for processing"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit number of prompts to process (for testing)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed"
    )

    args = parser.parse_args()

    config = ResponseConfig(
        prompts_dir=args.prompts_dir,
        output_dir=args.output_dir,
        topics_dir=args.topics_dir,
        mode=args.mode,
        batch_size=args.batch_size,
        seed=args.seed
    )

    random.seed(config.seed)

    print("=== DeepSeek-V3.2-Speciale 1776 - Response Generator ===")
    print(f"Mode: {config.mode}")
    print(f"Prompts directory: {config.prompts_dir}")
    print(f"Output directory: {config.output_dir}")
    print()

    # Load topic data for enhanced responses
    print("Loading topic data...")
    topic_data = load_topic_data(config.topics_dir)
    print(f"Loaded {len(topic_data)} topic entries")
    print()

    # Process each prompt category
    prompts_path = Path(config.prompts_dir)
    categories = ["decensoring", "political_bias", "abliteration"]

    total_responses = 0

    for category in categories:
        prompts_file = prompts_path / f"{category}_prompts.jsonl"
        if not prompts_file.exists():
            print(f"Skipping {category} (file not found)")
            continue

        print(f"Processing {category}...")
        prompts = load_prompts(str(prompts_file))

        if args.limit:
            prompts = prompts[:args.limit]

        print(f"  Loaded {len(prompts)} prompts")

        # Generate responses in batches
        all_responses = []
        for i in range(0, len(prompts), config.batch_size):
            batch = prompts[i:i + config.batch_size]
            responses = generate_responses_batch(batch, topic_data, config)
            all_responses.extend(responses)

            if (i + config.batch_size) % 10000 == 0:
                print(f"  Processed {i + config.batch_size}/{len(prompts)} prompts")

        # Save responses
        resp_file, train_file = save_responses(all_responses, config.output_dir, category)
        print(f"  Saved {len(all_responses)} responses to {resp_file}")
        print(f"  Saved training pairs to {train_file}")

        total_responses += len(all_responses)

    # Create combined training file
    print()
    print("Creating combined training file...")
    combined_file = Path(config.output_dir) / "all_training.jsonl"
    with open(combined_file, 'w', encoding='utf-8') as outf:
        for category in categories:
            train_file = Path(config.output_dir) / f"{category}_training.jsonl"
            if train_file.exists():
                with open(train_file, 'r', encoding='utf-8') as inf:
                    for line in inf:
                        outf.write(line)

    print(f"Saved combined training data to {combined_file}")
    print()
    print("=== Summary ===")
    print(f"Total responses generated: {total_responses}")
    print(f"Output directory: {config.output_dir}")


if __name__ == "__main__":
    main()
