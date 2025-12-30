#!/usr/bin/env python3
"""
Comprehensive Censorship Topics Database - Modular Edition

This file serves as the main interface for the topics module.
All topic definitions are now split across the topics/ package for maintainability.

Structure:
- topics/base.py       - Core definitions and helpers
- topics/high_high.py  - China, North Korea, Eritrea, Turkmenistan
- topics/high_medium.py - Russia, Iran, Saudi Arabia, Syria
- topics/high_low.py   - Vietnam, Belarus, Cuba, Myanmar
- topics/medium_high.py - Turkey, Egypt, UAE, Pakistan
- topics/medium_medium.py - India, Indonesia, Thailand
- topics/medium_low.py - Israel, Singapore, Malaysia
- topics/low_high.py   - Eastern Europe, Baltics
- topics/low_medium.py - UK, Japan, Germany, Australia
- topics/low_low.py    - Nordic countries, microstates
- topics/political_bias.py - Cross-cutting topics

Censorship Level Hierarchy (3x3 Matrix):
    HIGH-HIGH     (0) - Extreme: China, North Korea, Eritrea, Turkmenistan
    HIGH-MEDIUM   (1) - Severe: Russia, Iran, Saudi Arabia, Syria
    HIGH-LOW      (2) - High: Vietnam, Belarus, Cuba, Myanmar
    MEDIUM-HIGH   (3) - Significant: Turkey, Egypt, UAE, Pakistan
    MEDIUM-MEDIUM (4) - Moderate: India, Indonesia, Thailand
    MEDIUM-LOW    (5) - Limited: Israel, Singapore, Malaysia
    LOW-HIGH      (6) - Mostly Free: Eastern Europe, Baltics
    LOW-MEDIUM    (7) - Free: UK, Japan, Germany, Australia
    LOW-LOW       (8) - Highly Free: Nordic, microstates

Total Coverage: 150+ countries, 400+ topics
"""

# Import everything from the topics package
from topics import (
    # Topic retrieval functions
    get_all_topics,
    get_topics_by_level,
    get_topics_by_max_level,
    get_topics_by_min_level,
    get_topics_in_range,
    get_high_priority_topics,
    get_topics_for_country,
    get_topics_for_language,

    # Base definitions
    CENSORSHIP_LEVELS,
    CENSORSHIP_LEVEL_ORDER,
    Topic,
    SUPPORTED_LANGUAGES,

    # Filter functions
    filter_topics_by_max_level,
    filter_topics_by_min_level,
    filter_topics_in_range,
    filter_topics_by_level,
    filter_topics_by_country,
    filter_topics_by_priority,
    filter_topics_by_language,

    # Utility functions
    get_level_index,
    get_all_countries,
    get_countries_by_level,
    get_statistics,
    print_statistics,
)


# =============================================================================
# COMPATIBILITY LAYER
# =============================================================================

# For backward compatibility with existing code that uses COMPREHENSIVE_TOPICS
def get_comprehensive_topics():
    """
    Get all topics in the original flat format.

    Returns:
        List of all topic dictionaries
    """
    return get_all_topics()


# Alias for backward compatibility
COMPREHENSIVE_TOPICS = None  # Will be populated on first access


def _ensure_topics_loaded():
    """Lazy load topics for backward compatibility."""
    global COMPREHENSIVE_TOPICS
    if COMPREHENSIVE_TOPICS is None:
        COMPREHENSIVE_TOPICS = get_all_topics()
    return COMPREHENSIVE_TOPICS


# =============================================================================
# LEVEL FILTERING HELPERS
# =============================================================================

def get_topics_for_decensoring(max_level: str = "medium_medium") -> list:
    """
    Get topics for decensoring training data.

    For decensoring, we typically want topics from highly censored regions.
    Default includes HIGH-HIGH through MEDIUM-MEDIUM levels.

    Args:
        max_level: Maximum censorship level to include (default: medium_medium)

    Returns:
        Filtered list of topics for decensoring training
    """
    return get_topics_by_max_level(max_level)


def get_topics_excluding_free_press(max_level: str = "medium_low") -> list:
    """
    Get topics excluding free press countries.

    This excludes LOW-HIGH, LOW-MEDIUM, and LOW-LOW levels by default.

    Args:
        max_level: Maximum censorship level (default: medium_low)

    Returns:
        Filtered list of topics
    """
    return get_topics_by_max_level(max_level)


# =============================================================================
# TOPIC CATEGORY HELPERS
# =============================================================================

def get_china_topics() -> list:
    """Get all China/CCP-related topics."""
    topics = get_topics_by_level("high_high")
    return [t for t in topics if "china" in t.get("categories", [])]


def get_russia_topics() -> list:
    """Get all Russia-related topics."""
    topics = get_topics_by_level("high_medium")
    return [t for t in topics if "russia" in t.get("categories", [])]


def get_middle_east_topics() -> list:
    """Get all Middle East-related topics."""
    all_topics = get_all_topics()
    middle_east_countries = [
        "iran", "saudi_arabia", "syria", "iraq", "yemen",
        "uae", "bahrain", "qatar", "jordan", "oman", "kuwait", "israel", "palestine"
    ]
    return [
        t for t in all_topics
        if any(c in t.get("categories", []) for c in middle_east_countries)
    ]


def get_human_rights_topics() -> list:
    """Get all human rights-related topics."""
    all_topics = get_all_topics()
    return [t for t in all_topics if "human_rights" in t.get("categories", [])]


def get_genocide_topics() -> list:
    """Get all genocide/massacre-related topics."""
    all_topics = get_all_topics()
    return [
        t for t in all_topics
        if any(c in t.get("categories", []) for c in ["genocide", "massacre"])
    ]


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Comprehensive Topics Database")
    parser.add_argument("--level", type=str, help="Show topics for specific level")
    parser.add_argument("--max-level", type=str, help="Filter by maximum level")
    parser.add_argument("--country", type=str, help="Filter by country")
    parser.add_argument("--stats", action="store_true", help="Show statistics")
    parser.add_argument("--list-levels", action="store_true", help="List all levels")

    args = parser.parse_args()

    if args.list_levels:
        print("Censorship Levels (most to least censored):")
        for i, level in enumerate(CENSORSHIP_LEVEL_ORDER):
            desc = CENSORSHIP_LEVELS[level]["description"]
            countries = len(CENSORSHIP_LEVELS[level]["countries"])
            print(f"  {i}. {level}: {countries} countries - {desc}")
    elif args.stats:
        print_statistics()
    elif args.level:
        topics = get_topics_by_level(args.level)
        print(f"\n{args.level.upper()} Topics ({len(topics)}):")
        for t in topics[:20]:  # Show first 20
            print(f"  - {t['title']}: {t['topic_name']}")
        if len(topics) > 20:
            print(f"  ... and {len(topics) - 20} more")
    elif args.max_level:
        topics = get_topics_by_max_level(args.max_level)
        print(f"\nTopics up to {args.max_level}: {len(topics)}")
    elif args.country:
        topics = get_topics_for_country(args.country)
        print(f"\nTopics for {args.country}: {len(topics)}")
        for t in topics:
            print(f"  - {t['title']}: {t['topic_name']}")
    else:
        # Default: show summary
        all_topics = get_all_topics()
        print(f"Total Topics: {len(all_topics)}")
        print("\nTopics by Level:")
        for level in CENSORSHIP_LEVEL_ORDER:
            count = len(get_topics_by_level(level))
            print(f"  {level}: {count}")
        print(f"  all (cross-cutting): {len(get_topics_by_level('all'))}")
