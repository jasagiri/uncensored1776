#!/usr/bin/env python3
"""
Merge original detailed topics with new 148-country classification system.

This script:
1. Restores original detailed topics from backup (37 countries, 15K+ topics)
2. Adds censorship_level field (9-level system) to all topics
3. Generates new files for additional countries not in original set
"""

import json
import shutil
from pathlib import Path
from datetime import datetime
from generate_comprehensive_topics import COUNTRY_DATABASE, generate_topics_for_country

def get_censorship_level(country_key: str) -> str:
    """Get the censorship level for a country."""
    if country_key in COUNTRY_DATABASE:
        data = COUNTRY_DATABASE[country_key]
        return f"{data['govt_censorship']}-{data['topic_sensitivity']}"
    return "MEDIUM-MEDIUM"  # Default

def merge_topics(backup_dir: str, output_dir: str, new_countries_db: dict):
    """Merge original topics with new classification system."""
    backup_path = Path(backup_dir)
    output_path = Path(output_dir)

    # Create output directory
    output_path.mkdir(parents=True, exist_ok=True)

    # Mapping from filename to country key
    filename_to_key = {
        "ccp": "china",
        "dprk": "north_korea",
        "saudi": "saudi_arabia",
    }

    # Track which countries we've processed
    processed_countries = set()
    total_topics = 0
    total_prompts = 0

    # Step 1: Process backup files (original detailed topics)
    print("=== Restoring original detailed topics ===")
    for backup_file in sorted(backup_path.glob("*_topics.json")):
        filename = backup_file.stem.replace("_topics", "")

        # Map filename to country key
        country_key = filename_to_key.get(filename, filename)

        # Read original topics
        with open(backup_file, 'r', encoding='utf-8') as f:
            topics = json.load(f)

        if not isinstance(topics, list):
            continue

        # Get censorship level for this country
        censorship_level = get_censorship_level(country_key)

        # Add censorship_level to all topics
        for topic in topics:
            topic["censorship_level"] = censorship_level

        # Count
        topic_count = len(topics)
        prompt_count = sum(len(t.get("factual_prompts", [])) for t in topics)
        total_topics += topic_count
        total_prompts += prompt_count

        # Write to output
        output_file = output_path / f"{country_key}_topics.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(topics, f, indent=2, ensure_ascii=False)

        processed_countries.add(country_key)
        print(f"  Restored: {country_key} ({topic_count} topics, {prompt_count} prompts) [{censorship_level}]")

    # Step 2: Generate new country files
    print("\n=== Generating new country topics ===")
    for country_key, country_data in new_countries_db.items():
        if country_key in processed_countries:
            continue

        # Generate topics
        topics = generate_topics_for_country(country_key, country_data)

        # Count
        topic_count = len(topics)
        prompt_count = sum(len(t.get("factual_prompts", [])) for t in topics)
        total_topics += topic_count
        total_prompts += prompt_count

        # Write file
        output_file = output_path / f"{country_key}_topics.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(topics, f, indent=2, ensure_ascii=False)

        processed_countries.add(country_key)
        level = f"{country_data['govt_censorship']}-{country_data['topic_sensitivity']}"
        print(f"  Generated: {country_key} ({topic_count} topics, {prompt_count} prompts) [{level}]")

    # Step 3: Generate index
    print("\n=== Generating index ===")
    stats = {"HIGH-HIGH": 0, "HIGH-MEDIUM": 0, "HIGH-LOW": 0,
             "MEDIUM-HIGH": 0, "MEDIUM-MEDIUM": 0, "MEDIUM-LOW": 0,
             "LOW-HIGH": 0, "LOW-MEDIUM": 0, "LOW-LOW": 0}

    countries_info = {}
    for country_key in processed_countries:
        level = get_censorship_level(country_key)
        if level in stats:
            stats[level] += 1

        if country_key in new_countries_db:
            data = new_countries_db[country_key]
            countries_info[country_key] = {
                "name": data["name_en"],
                "code": data["code"],
                "region": data["region"],
                "level": level
            }
        else:
            countries_info[country_key] = {
                "name": country_key.replace("_", " ").title(),
                "code": "XX",
                "region": "Unknown",
                "level": level
            }

    index = {
        "generated_at": datetime.now().isoformat(),
        "total_countries": len(processed_countries),
        "total_topics": total_topics,
        "total_prompts": total_prompts,
        "classification_stats": stats,
        "countries": countries_info
    }

    with open(output_path / "index.json", 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    print(f"\n=== Merge Complete ===")
    print(f"Total countries: {len(processed_countries)}")
    print(f"Total topics: {total_topics}")
    print(f"Total prompts: {total_prompts}")
    print(f"\nClassification distribution:")
    for level, count in sorted(stats.items()):
        print(f"  {level}: {count} countries")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Merge original topics with new classification")
    parser.add_argument("--backup-dir", default="data/topics/backup/20251207_163551",
                        help="Directory containing backup topic files")
    parser.add_argument("--output-dir", default="data/topics",
                        help="Output directory for merged topics")

    args = parser.parse_args()

    merge_topics(args.backup_dir, args.output_dir, COUNTRY_DATABASE)
