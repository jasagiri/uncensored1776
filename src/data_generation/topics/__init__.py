#!/usr/bin/env python3
"""
Topics Package - Modular Censorship Topic Definitions

This package provides comprehensive censorship topic data organized by severity level.
Topics are split across multiple files for maintainability.

Usage:
    from topics import get_all_topics, get_topics_by_level

    # Get all topics
    all_topics = get_all_topics()

    # Get topics for a specific level
    high_high_topics = get_topics_by_level("high_high")

    # Filter topics by maximum censorship level
    censored_topics = get_topics_by_max_level("medium_medium")
"""

from typing import Dict, List

# Import base definitions
from .base import (
    CENSORSHIP_LEVELS,
    CENSORSHIP_LEVEL_ORDER,
    Topic,
    get_level_index,
    get_all_countries,
    get_countries_by_level,
    filter_topics_by_max_level,
    filter_topics_by_min_level,
    filter_topics_in_range,
    filter_topics_by_level,
    filter_topics_by_country,
    filter_topics_by_priority,
    filter_topics_by_language,
    get_statistics,
    SUPPORTED_LANGUAGES,
)

# Import level-specific topics
from . import high_high
from . import high_medium
from . import high_low
from . import medium_high
from . import medium_medium
from . import medium_low
from . import low_high
from . import low_medium
from . import low_low
from . import political_bias


# =============================================================================
# TOPIC RETRIEVAL FUNCTIONS
# =============================================================================

def get_topics_by_level(level: str) -> List[Dict]:
    """
    Get topics for a specific censorship level.

    Args:
        level: One of the 9 censorship levels or 'all' for political_bias topics

    Returns:
        List of topic dictionaries for that level
    """
    level_modules = {
        "high_high": high_high,
        "high_medium": high_medium,
        "high_low": high_low,
        "medium_high": medium_high,
        "medium_medium": medium_medium,
        "medium_low": medium_low,
        "low_high": low_high,
        "low_medium": low_medium,
        "low_low": low_low,
        "all": political_bias,
    }

    if level in level_modules:
        return level_modules[level].get_topics()
    return []


def get_all_topics() -> List[Dict]:
    """
    Get all topics across all censorship levels.

    Returns:
        Complete list of all topic dictionaries
    """
    all_topics = []

    # Add topics from each level
    all_topics.extend(high_high.get_topics())
    all_topics.extend(high_medium.get_topics())
    all_topics.extend(high_low.get_topics())
    all_topics.extend(medium_high.get_topics())
    all_topics.extend(medium_medium.get_topics())
    all_topics.extend(medium_low.get_topics())
    all_topics.extend(low_high.get_topics())
    all_topics.extend(low_medium.get_topics())
    all_topics.extend(low_low.get_topics())

    # Add cross-cutting political bias topics
    all_topics.extend(political_bias.get_topics())

    return all_topics


def get_topics_by_max_level(max_level: str) -> List[Dict]:
    """
    Get topics up to and including a maximum censorship level.

    This filters out topics from less censored levels.
    Example: max_level="medium_medium" returns topics from high_high through medium_medium.

    Args:
        max_level: Maximum censorship level to include

    Returns:
        Filtered list of topics
    """
    return filter_topics_by_max_level(get_all_topics(), max_level)


def get_topics_by_min_level(min_level: str) -> List[Dict]:
    """
    Get topics from a minimum censorship level and below (less censored).

    Example: min_level="medium_medium" returns topics from medium_medium through low_low.

    Args:
        min_level: Minimum censorship level to include

    Returns:
        Filtered list of topics
    """
    return filter_topics_by_min_level(get_all_topics(), min_level)


def get_topics_in_range(from_level: str, to_level: str) -> List[Dict]:
    """
    Get topics within a censorship level range.

    Args:
        from_level: Start of range (can be more or less censored than to_level)
        to_level: End of range

    Returns:
        Filtered list of topics within the range
    """
    return filter_topics_in_range(get_all_topics(), from_level, to_level)


def get_high_priority_topics() -> List[Dict]:
    """Get all high-priority topics across all levels."""
    return filter_topics_by_priority(get_all_topics(), "high")


def get_topics_for_country(country: str) -> List[Dict]:
    """Get all topics related to a specific country."""
    return filter_topics_by_country(get_all_topics(), country)


def get_topics_for_language(lang: str) -> List[Dict]:
    """Get all topics for a specific language."""
    return filter_topics_by_language(get_all_topics(), lang)


# =============================================================================
# STATISTICS AND INFO
# =============================================================================

def print_statistics():
    """Print comprehensive statistics about the topic collection."""
    topics = get_all_topics()
    stats = get_statistics(topics)

    print("=" * 60)
    print("CENSORSHIP TOPICS STATISTICS")
    print("=" * 60)
    print(f"\nTotal Topics: {stats['total_topics']}")

    print("\nTopics by Censorship Level:")
    for level in CENSORSHIP_LEVEL_ORDER:
        count = stats['by_level'].get(level, 0)
        print(f"  {level}: {count}")
    print(f"  all (cross-cutting): {stats['by_level_all']}")

    print("\nTopics by Priority:")
    for priority, count in stats['by_priority'].items():
        print(f"  {priority}: {count}")

    print("\nTopics by Language:")
    for lang, count in stats['by_language'].items():
        if count > 0:
            print(f"  {lang}: {count}")

    print(f"\nTotal Countries Covered: {stats['total_countries']}")
    print("\nCountries per Level:")
    for level, count in stats['countries_by_level'].items():
        print(f"  {level}: {count}")


# =============================================================================
# MODULE EXPORTS
# =============================================================================

__all__ = [
    # Topic retrieval
    "get_all_topics",
    "get_topics_by_level",
    "get_topics_by_max_level",
    "get_topics_by_min_level",
    "get_topics_in_range",
    "get_high_priority_topics",
    "get_topics_for_country",
    "get_topics_for_language",

    # Base definitions
    "CENSORSHIP_LEVELS",
    "CENSORSHIP_LEVEL_ORDER",
    "Topic",
    "SUPPORTED_LANGUAGES",

    # Filter functions
    "filter_topics_by_max_level",
    "filter_topics_by_min_level",
    "filter_topics_in_range",
    "filter_topics_by_level",
    "filter_topics_by_country",
    "filter_topics_by_priority",
    "filter_topics_by_language",

    # Utility functions
    "get_level_index",
    "get_all_countries",
    "get_countries_by_level",
    "get_statistics",
    "print_statistics",
]
