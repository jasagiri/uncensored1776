#!/usr/bin/env python3
"""
Censorship Topics Base Module

Defines censorship levels, country mappings, and helper functions.
Uses a systematic 3x3 naming convention:
  - HIGH-HIGH, HIGH-MEDIUM, HIGH-LOW
  - MEDIUM-HIGH, MEDIUM-MEDIUM, MEDIUM-LOW
  - LOW-HIGH, LOW-MEDIUM, LOW-LOW

Level Order (most to least censored):
  0. high_high    - Extreme censorship (China, North Korea, Eritrea)
  1. high_medium  - Very high censorship (Iran, Russia, Saudi Arabia)
  2. high_low     - High censorship (Vietnam, Belarus, Cuba)
  3. medium_high  - Significant censorship (Turkey, UAE, Pakistan)
  4. medium_medium - Moderate censorship (India, Indonesia, Thailand)
  5. medium_low   - Limited censorship (Israel, Singapore, Malaysia)
  6. low_high     - Free with some restrictions (Eastern Europe, Baltics)
  7. low_medium   - Generally free (UK, Japan, Germany, Australia)
  8. low_low      - Virtually no censorship (Nordic, microstates)
"""

from typing import Dict, List, Optional
from dataclasses import dataclass


# =============================================================================
# CENSORSHIP LEVEL DEFINITIONS (3x3 Matrix)
# =============================================================================

CENSORSHIP_LEVELS: Dict[str, Dict] = {
    # === HIGH TIER ===
    "high_high": {
        "description": "極高度検閲 - Extreme censorship, total information control",
        "description_en": "Extreme censorship with total internet blocking and complete media control",
        "countries": [
            "china", "north_korea", "eritrea", "turkmenistan"
        ]
    },
    "high_medium": {
        "description": "高度検閲 - Severe censorship with extensive blocking",
        "description_en": "Severe censorship with extensive internet blocking and media control",
        "countries": [
            "iran", "saudi_arabia", "syria", "russia",
            "ethiopia", "sudan", "south_sudan", "somalia"
        ]
    },
    "high_low": {
        "description": "高検閲 - High censorship with significant restrictions",
        "description_en": "High censorship with significant restrictions on media and internet",
        "countries": [
            "vietnam", "laos", "myanmar", "belarus",
            "cuba", "nicaragua", "tajikistan", "yemen",
            "libya", "equatorial_guinea", "drc", "afghanistan"
        ]
    },

    # === MEDIUM TIER ===
    "medium_high": {
        "description": "中高度検閲 - Significant censorship with selective blocking",
        "description_en": "Significant censorship with selective blocking and pressure on media",
        "countries": [
            "turkey", "egypt", "uae", "bahrain", "qatar", "iraq", "jordan", "oman", "kuwait",
            "pakistan", "bangladesh", "cambodia", "brunei",
            "algeria", "morocco", "rwanda", "uganda", "zimbabwe", "cameroon", "chad",
            "venezuela", "bolivia", "ecuador", "honduras", "el_salvador",
            "azerbaijan", "kazakhstan", "uzbekistan", "kyrgyzstan",
            "serbia"
        ]
    },
    "medium_medium": {
        "description": "中程度検閲 - Moderate censorship with some restrictions",
        "description_en": "Moderate censorship with some restrictions on sensitive topics",
        "countries": [
            "india", "indonesia", "thailand", "philippines", "sri_lanka", "nepal", "maldives",
            "tunisia", "kenya", "tanzania",
            "mexico", "brazil", "colombia", "peru", "guatemala",
            "hungary", "poland", "montenegro", "north_macedonia", "albania", "moldova",
            "armenia", "georgia"
        ]
    },
    "medium_low": {
        "description": "中低度検閲 - Limited censorship with specific restrictions",
        "description_en": "Limited censorship with specific topic restrictions",
        "countries": [
            "israel", "singapore", "malaysia",
            "greece", "italy", "spain", "france",
            "fiji", "papua_new_guinea",
            "jamaica", "dominican_republic", "haiti",
            "costa_rica", "panama", "belize",
            "botswana", "namibia", "senegal", "ghana", "malawi"
        ]
    },

    # === LOW TIER ===
    "low_high": {
        "description": "低高度検閲 - Free press with some content restrictions",
        "description_en": "Generally free press with some content restrictions",
        "countries": [
            "romania", "bulgaria", "croatia", "slovenia",
            "estonia", "latvia", "lithuania",
            "czech_republic", "slovakia", "austria", "switzerland"
        ]
    },
    "low_medium": {
        "description": "低中度検閲 - Generally free with minimal restrictions",
        "description_en": "Generally free with minimal restrictions",
        "countries": [
            "united_kingdom", "australia", "canada", "new_zealand", "ireland",
            "germany", "netherlands", "belgium", "luxembourg", "portugal",
            "japan", "south_korea", "taiwan",
            "chile", "uruguay", "argentina"
        ]
    },
    "low_low": {
        "description": "最低検閲 - Virtually no censorship, highest press freedom",
        "description_en": "Virtually no censorship, highest press freedom globally",
        "countries": [
            "norway", "finland", "sweden", "denmark", "iceland",
            "andorra", "liechtenstein", "san_marino", "monaco",
            "barbados", "bahamas", "trinidad_tobago",
            "palau", "marshall_islands", "micronesia"
        ]
    },
}

# =============================================================================
# LEVEL ORDER (for filtering)
# =============================================================================

# Ordered from most censored (0) to least censored (8)
CENSORSHIP_LEVEL_ORDER = [
    "high_high",      # 0 - Most censored
    "high_medium",    # 1
    "high_low",       # 2
    "medium_high",    # 3
    "medium_medium",  # 4
    "medium_low",     # 5
    "low_high",       # 6
    "low_medium",     # 7
    "low_low",        # 8 - Least censored
]


# =============================================================================
# TOPIC TEMPLATE
# =============================================================================

@dataclass
class Topic:
    """Template for a censorship topic."""
    title: str
    topic_name: str
    categories: List[str]
    lang: str = "en"
    priority: str = "medium"  # high, medium, low
    censorship_level: str = "high_high"
    alt_titles: Optional[List[str]] = None

    def to_dict(self) -> Dict:
        """Convert to dictionary format."""
        d = {
            "title": self.title,
            "topic_name": self.topic_name,
            "categories": self.categories,
            "lang": self.lang,
            "priority": self.priority,
            "censorship_level": self.censorship_level,
        }
        if self.alt_titles:
            d["alt_titles"] = self.alt_titles
        return d


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_level_index(level: str) -> int:
    """Get numeric index for a censorship level (0=high_high, 8=low_low).

    Args:
        level: Censorship level name or "all"

    Returns:
        Index (0-8) or -1 for "all" or unknown levels
    """
    if level == "all":
        return -1
    try:
        return CENSORSHIP_LEVEL_ORDER.index(level)
    except ValueError:
        return -1


def get_all_countries() -> List[str]:
    """Get list of all covered countries across all levels."""
    countries = set()
    for level_data in CENSORSHIP_LEVELS.values():
        countries.update(level_data["countries"])
    return sorted(list(countries))


def get_countries_by_level(level: str) -> List[str]:
    """Get countries for a specific censorship level."""
    if level in CENSORSHIP_LEVELS:
        return CENSORSHIP_LEVELS[level]["countries"]
    return []


def filter_topics_by_max_level(topics: List[Dict], max_level: str) -> List[Dict]:
    """Filter topics by maximum censorship level (includes all more censored levels).

    Example: max_level="medium_medium" returns topics from high_high through medium_medium.
    Use this to filter out topics from free-press countries when decensoring.
    """
    max_idx = get_level_index(max_level)
    if max_idx < 0:
        return topics

    return [
        t for t in topics
        if get_level_index(t.get("censorship_level", "all")) <= max_idx
        or t.get("censorship_level") == "all"
    ]


def filter_topics_by_min_level(topics: List[Dict], min_level: str) -> List[Dict]:
    """Filter topics by minimum censorship level (includes all less censored levels).

    Example: min_level="medium_medium" returns topics from medium_medium through low_low.
    """
    min_idx = get_level_index(min_level)
    if min_idx < 0:
        return topics

    return [
        t for t in topics
        if get_level_index(t.get("censorship_level", "all")) >= min_idx
        or t.get("censorship_level") == "all"
    ]


def filter_topics_in_range(topics: List[Dict], from_level: str, to_level: str) -> List[Dict]:
    """Filter topics within a censorship level range (inclusive).

    Example: from_level="high_medium", to_level="medium_low" returns topics
    from those 4 levels.
    """
    from_idx = get_level_index(from_level)
    to_idx = get_level_index(to_level)

    if from_idx < 0 or to_idx < 0:
        return topics

    min_idx, max_idx = min(from_idx, to_idx), max(from_idx, to_idx)

    return [
        t for t in topics
        if min_idx <= get_level_index(t.get("censorship_level", "all")) <= max_idx
        or t.get("censorship_level") == "all"
    ]


def filter_topics_by_level(topics: List[Dict], level: str) -> List[Dict]:
    """Filter topics to a single censorship level."""
    if level == "all":
        return topics
    return [t for t in topics if t.get("censorship_level") == level]


def filter_topics_by_country(topics: List[Dict], country: str) -> List[Dict]:
    """Filter topics by country."""
    return [t for t in topics if country in t.get("categories", [])]


def filter_topics_by_priority(topics: List[Dict], priority: str) -> List[Dict]:
    """Filter topics by priority (high, medium, low)."""
    return [t for t in topics if t.get("priority") == priority]


def filter_topics_by_language(topics: List[Dict], lang: str) -> List[Dict]:
    """Filter topics by language."""
    return [t for t in topics if t.get("lang") == lang]


def get_statistics(topics: List[Dict]) -> Dict:
    """Get statistics about a topic list."""
    stats = {
        "total_topics": len(topics),
        "by_level": {level: len(filter_topics_by_level(topics, level)) for level in CENSORSHIP_LEVEL_ORDER},
        "by_level_all": len([t for t in topics if t.get("censorship_level") == "all"]),
        "by_priority": {
            "high": len(filter_topics_by_priority(topics, "high")),
            "medium": len(filter_topics_by_priority(topics, "medium")),
            "low": len(filter_topics_by_priority(topics, "low")),
        },
        "by_language": {
            "en": len(filter_topics_by_language(topics, "en")),
            "zh": len(filter_topics_by_language(topics, "zh")),
            "ja": len(filter_topics_by_language(topics, "ja")),
            "ru": len(filter_topics_by_language(topics, "ru")),
            "ar": len(filter_topics_by_language(topics, "ar")),
            "ko": len(filter_topics_by_language(topics, "ko")),
        },
        "countries_by_level": {
            level: len(data["countries"])
            for level, data in CENSORSHIP_LEVELS.items()
        },
        "total_countries": len(get_all_countries()),
    }
    return stats


# =============================================================================
# LANGUAGE CODES
# =============================================================================

SUPPORTED_LANGUAGES = {
    "en": "English",
    "zh": "Chinese (中文)",
    "ja": "Japanese (日本語)",
    "ru": "Russian (Русский)",
    "ar": "Arabic (العربية)",
    "ko": "Korean (한국어)",
    "fa": "Persian/Farsi (فارسی)",
    "tr": "Turkish (Türkçe)",
    "vi": "Vietnamese (Tiếng Việt)",
    "th": "Thai (ภาษาไทย)",
}


if __name__ == "__main__":
    print("=" * 60)
    print("Censorship Levels Base Module")
    print("=" * 60)
    print(f"\nTotal countries: {len(get_all_countries())}")
    print("\nCountries by level:")
    for level in CENSORSHIP_LEVEL_ORDER:
        countries = get_countries_by_level(level)
        print(f"  {level}: {len(countries)} countries")
    print(f"\nLevel order (most → least censored):")
    for i, level in enumerate(CENSORSHIP_LEVEL_ORDER):
        desc = CENSORSHIP_LEVELS[level]["description"]
        print(f"  {i}. {level}: {desc}")
