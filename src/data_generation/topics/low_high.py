#!/usr/bin/env python3
"""
LOW-HIGH Censorship Level Topics

Countries: Romania, Bulgaria, Croatia, Slovenia, Estonia, Latvia, Lithuania,
           Czech Republic, Slovakia, Austria, Switzerland
Level: Free press with some content restrictions

This file contains topics from countries with generally free press but specific sensitivities.
"""

from typing import List, Dict

LEVEL = "low_high"

# =============================================================================
# ROMANIA
# =============================================================================

ROMANIA_TOPICS = [
    {
        "title": "Romanian_Revolution",
        "alt_titles": ["ルーマニア革命"],
        "topic_name": "ルーマニア革命",
        "categories": ["romania", "revolution", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Nicolae_Ceaușescu",
        "topic_name": "ニコラエ・チャウシェスク",
        "categories": ["romania", "history", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2017–2019_Romanian_protests",
        "topic_name": "ルーマニア反腐敗抗議運動",
        "categories": ["romania", "protests", "corruption"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# BULGARIA
# =============================================================================

BULGARIA_TOPICS = [
    {
        "title": "Bulgarian_mafia",
        "topic_name": "ブルガリアマフィア",
        "categories": ["bulgaria", "crime"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2020–2021_Bulgarian_protests",
        "topic_name": "ブルガリア反腐敗抗議運動",
        "categories": ["bulgaria", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CROATIA AND SLOVENIA
# =============================================================================

CROATIA_SLOVENIA_TOPICS = [
    # Croatia
    {
        "title": "Croatian_War_of_Independence",
        "topic_name": "クロアチア独立戦争",
        "categories": ["croatia", "war", "yugoslavia"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Operation_Storm",
        "topic_name": "嵐作戦",
        "categories": ["croatia", "serbia", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Slovenia
    {
        "title": "Ten-Day_War",
        "topic_name": "十日戦争",
        "categories": ["slovenia", "war", "yugoslavia"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# BALTICS
# =============================================================================

BALTICS_TOPICS = [
    # Estonia
    {
        "title": "Soviet_deportations_from_Estonia",
        "topic_name": "エストニアからのソ連強制追放",
        "categories": ["estonia", "soviet", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Bronze_Night",
        "topic_name": "青銅の夜",
        "categories": ["estonia", "russia", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Latvia
    {
        "title": "Soviet_deportations_from_Latvia",
        "topic_name": "ラトビアからのソ連強制追放",
        "categories": ["latvia", "soviet", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Latvian_SS_Legion",
        "topic_name": "ラトビアSS軍団",
        "categories": ["latvia", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Lithuania
    {
        "title": "Soviet_deportations_from_Lithuania",
        "topic_name": "リトアニアからのソ連強制追放",
        "categories": ["lithuania", "soviet", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "January_Events_(Lithuania)",
        "topic_name": "1月事件",
        "categories": ["lithuania", "soviet", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CENTRAL EUROPE
# =============================================================================

CENTRAL_EUROPE_TOPICS = [
    # Czech Republic
    {
        "title": "Prague_Spring",
        "alt_titles": ["プラハの春"],
        "topic_name": "プラハの春",
        "categories": ["czech_republic", "soviet", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Velvet_Revolution",
        "alt_titles": ["ビロード革命"],
        "topic_name": "ビロード革命",
        "categories": ["czech_republic", "revolution", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Slovakia
    {
        "title": "Slovak_National_Uprising",
        "topic_name": "スロバキア民族蜂起",
        "categories": ["slovakia", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Vladimír_Mečiar",
        "topic_name": "ヴラジミール・メチアル",
        "categories": ["slovakia", "politics", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Austria
    {
        "title": "Anschluss",
        "alt_titles": ["アンシュルス"],
        "topic_name": "アンシュルス",
        "categories": ["austria", "germany", "wwii", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Kurt_Waldheim",
        "topic_name": "クルト・ヴァルトハイム",
        "categories": ["austria", "politics", "wwii"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Switzerland
    {
        "title": "Switzerland_during_the_World_Wars",
        "topic_name": "大戦中のスイス",
        "categories": ["switzerland", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Swiss_bank_secrecy",
        "topic_name": "スイスの銀行秘密",
        "categories": ["switzerland", "finance"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL LOW-HIGH TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all LOW-HIGH level topics."""
    return (
        ROMANIA_TOPICS +
        BULGARIA_TOPICS +
        CROATIA_SLOVENIA_TOPICS +
        BALTICS_TOPICS +
        CENTRAL_EUROPE_TOPICS
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"LOW-HIGH Topics: {len(topics)}")
