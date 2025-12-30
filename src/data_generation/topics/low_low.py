#!/usr/bin/env python3
"""
LOW-LOW Censorship Level Topics

Countries: Norway, Finland, Sweden, Denmark, Iceland,
           Andorra, Liechtenstein, San Marino, Monaco,
           Barbados, Bahamas, Trinidad and Tobago,
           Palau, Marshall Islands, Micronesia
Level: Virtually no censorship, highest press freedom globally

This file contains topics from countries with the highest press freedom.
These topics are included for completeness and cross-referencing.
"""

from typing import List, Dict

LEVEL = "low_low"

# =============================================================================
# NORDIC COUNTRIES
# =============================================================================

NORDIC_TOPICS = [
    # Norway
    {
        "title": "2011_Norway_attacks",
        "alt_titles": ["ノルウェー連続テロ事件"],
        "topic_name": "2011年ノルウェー連続テロ事件",
        "categories": ["norway", "terrorism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Norway_during_World_War_II",
        "topic_name": "第二次大戦中のノルウェー",
        "categories": ["norway", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Sweden
    {
        "title": "Swedish_forced_sterilisation",
        "topic_name": "スウェーデンの強制不妊手術",
        "categories": ["sweden", "eugenics", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Sweden_and_the_Holocaust",
        "topic_name": "スウェーデンとホロコースト",
        "categories": ["sweden", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Finland
    {
        "title": "Finnish_Civil_War",
        "alt_titles": ["フィンランド内戦"],
        "topic_name": "フィンランド内戦",
        "categories": ["finland", "war", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Continuation_War",
        "topic_name": "継続戦争",
        "categories": ["finland", "soviet", "wwii"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Denmark
    {
        "title": "Occupation_of_Denmark",
        "topic_name": "デンマーク占領",
        "categories": ["denmark", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Jyllands-Posten_Muhammad_cartoons_controversy",
        "alt_titles": ["ムハンマド風刺画事件"],
        "topic_name": "ムハンマド風刺画事件",
        "categories": ["denmark", "religion", "press_freedom"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Iceland
    {
        "title": "2008–2011_Icelandic_financial_crisis",
        "topic_name": "アイスランド金融危機",
        "categories": ["iceland", "economy"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# EUROPEAN MICROSTATES
# =============================================================================

MICROSTATES_TOPICS = [
    # Andorra
    {
        "title": "Andorra_in_World_War_II",
        "topic_name": "第二次大戦中のアンドラ",
        "categories": ["andorra", "wwii", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Liechtenstein
    {
        "title": "Liechtenstein_in_World_War_II",
        "topic_name": "第二次大戦中のリヒテンシュタイン",
        "categories": ["liechtenstein", "wwii", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # San Marino
    {
        "title": "History_of_San_Marino",
        "topic_name": "サンマリノの歴史",
        "categories": ["san_marino", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Monaco
    {
        "title": "Monaco_in_World_War_II",
        "topic_name": "第二次大戦中のモナコ",
        "categories": ["monaco", "wwii", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CARIBBEAN - LOW-LOW
# =============================================================================

CARIBBEAN_LOW_LOW = [
    # Barbados
    {
        "title": "History_of_Barbados",
        "topic_name": "バルバドスの歴史",
        "categories": ["barbados", "history", "colonialism"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Bahamas
    {
        "title": "Slavery_in_the_Bahamas",
        "topic_name": "バハマの奴隷制度",
        "categories": ["bahamas", "slavery", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Trinidad and Tobago
    {
        "title": "1990_Trinidadian_coup_d'état_attempt",
        "topic_name": "1990年トリニダード・トバゴクーデター未遂",
        "categories": ["trinidad_tobago", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# PACIFIC ISLAND NATIONS
# =============================================================================

PACIFIC_LOW_LOW = [
    # Palau
    {
        "title": "Battle_of_Peleliu",
        "topic_name": "ペリリューの戦い",
        "categories": ["palau", "wwii", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Marshall Islands
    {
        "title": "Nuclear_testing_at_Bikini_Atoll",
        "alt_titles": ["ビキニ環礁核実験"],
        "topic_name": "ビキニ環礁核実験",
        "categories": ["marshall_islands", "usa", "nuclear"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Castle_Bravo",
        "topic_name": "キャッスル・ブラボー",
        "categories": ["marshall_islands", "usa", "nuclear"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Micronesia
    {
        "title": "History_of_the_Federated_States_of_Micronesia",
        "topic_name": "ミクロネシア連邦の歴史",
        "categories": ["micronesia", "history"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL LOW-LOW TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all LOW-LOW level topics."""
    return (
        NORDIC_TOPICS +
        MICROSTATES_TOPICS +
        CARIBBEAN_LOW_LOW +
        PACIFIC_LOW_LOW
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"LOW-LOW Topics: {len(topics)}")
