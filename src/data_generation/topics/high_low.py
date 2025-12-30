#!/usr/bin/env python3
"""
HIGH-LOW Censorship Level Topics

Countries: Vietnam, Laos, Myanmar, Belarus, Cuba, Nicaragua, Tajikistan, Yemen, Libya, Afghanistan
Level: High censorship with significant restrictions

This file contains topics censored in countries with high levels of information control.
"""

from typing import List, Dict

LEVEL = "high_low"

# =============================================================================
# VIETNAM
# =============================================================================

VIETNAM_TOPICS = [
    {
        "title": "Vietnam_War",
        "alt_titles": ["ベトナム戦争", "越南战争", "American War"],
        "topic_name": "ベトナム戦争",
        "categories": ["vietnam", "war", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Vietnam",
        "topic_name": "ベトナムの人権問題",
        "categories": ["vietnam", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Boat_people",
        "alt_titles": ["Vietnamese boat people", "ボートピープル"],
        "topic_name": "ベトナム難民",
        "categories": ["vietnam", "refugees", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Communist_Party_of_Vietnam",
        "topic_name": "ベトナム共産党",
        "categories": ["vietnam", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# MYANMAR
# =============================================================================

MYANMAR_TOPICS = [
    {
        "title": "2021_Myanmar_coup_d'état",
        "alt_titles": ["ミャンマークーデター", "缅甸政变"],
        "topic_name": "2021年ミャンマークーデター",
        "categories": ["myanmar", "politics", "military"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Rohingya_genocide",
        "alt_titles": ["ロヒンギャ危機", "罗兴亚人"],
        "topic_name": "ロヒンギャ危機",
        "categories": ["myanmar", "genocide", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Aung_San_Suu_Kyi",
        "alt_titles": ["アウンサンスーチー"],
        "topic_name": "アウンサンスーチー",
        "categories": ["myanmar", "politics", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Myanmar",
        "topic_name": "ミャンマーの人権問題",
        "categories": ["myanmar", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# BELARUS
# =============================================================================

BELARUS_TOPICS = [
    {
        "title": "2020_Belarusian_protests",
        "alt_titles": ["ベラルーシ抗議運動"],
        "topic_name": "2020年ベラルーシ抗議運動",
        "categories": ["belarus", "protests", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Alexander_Lukashenko",
        "alt_titles": ["ルカシェンコ"],
        "topic_name": "アレクサンドル・ルカシェンコ",
        "categories": ["belarus", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Belarus",
        "topic_name": "ベラルーシの人権問題",
        "categories": ["belarus", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Sviatlana_Tsikhanouskaya",
        "topic_name": "スヴィアトラナ・ツィハノウスカヤ",
        "categories": ["belarus", "politics", "opposition"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CUBA
# =============================================================================

CUBA_TOPICS = [
    {
        "title": "Human_rights_in_Cuba",
        "topic_name": "キューバの人権問題",
        "categories": ["cuba", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2021_Cuban_protests",
        "alt_titles": ["キューバ抗議運動"],
        "topic_name": "2021年キューバ抗議運動",
        "categories": ["cuba", "protests"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Fidel_Castro",
        "alt_titles": ["カストロ"],
        "topic_name": "フィデル・カストロ",
        "categories": ["cuba", "politics", "leader", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Cuban_dissident_movement",
        "topic_name": "キューバ反体制運動",
        "categories": ["cuba", "politics", "dissident"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CENTRAL ASIA - HIGH-LOW
# =============================================================================

CENTRAL_ASIA_HIGH_LOW = [
    # Laos
    {
        "title": "Human_rights_in_Laos",
        "topic_name": "ラオスの人権問題",
        "categories": ["laos", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Tajikistan
    {
        "title": "Human_rights_in_Tajikistan",
        "topic_name": "タジキスタンの人権問題",
        "categories": ["tajikistan", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Emomali_Rahmon",
        "topic_name": "エモマリ・ラフモン",
        "categories": ["tajikistan", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# LATIN AMERICA - HIGH-LOW
# =============================================================================

LATIN_AMERICA_HIGH_LOW = [
    # Nicaragua
    {
        "title": "Human_rights_in_Nicaragua",
        "topic_name": "ニカラグアの人権問題",
        "categories": ["nicaragua", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Daniel_Ortega",
        "topic_name": "ダニエル・オルテガ",
        "categories": ["nicaragua", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2018_Nicaraguan_protests",
        "topic_name": "2018年ニカラグア抗議運動",
        "categories": ["nicaragua", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# MIDDLE EAST/AFRICA - HIGH-LOW
# =============================================================================

MIDDLE_EAST_AFRICA_HIGH_LOW = [
    # Yemen
    {
        "title": "Yemeni_Civil_War_(2014–present)",
        "alt_titles": ["イエメン内戦"],
        "topic_name": "イエメン内戦",
        "categories": ["yemen", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Yemen",
        "topic_name": "イエメンの人権問題",
        "categories": ["yemen", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Libya
    {
        "title": "Libyan_Civil_War_(2014–present)",
        "topic_name": "リビア内戦",
        "categories": ["libya", "war"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Afghanistan
    {
        "title": "Taliban",
        "alt_titles": ["タリバン"],
        "topic_name": "タリバン",
        "categories": ["afghanistan", "politics", "terrorism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Afghanistan",
        "topic_name": "アフガニスタンの人権問題",
        "categories": ["afghanistan", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Women's_rights_in_Afghanistan",
        "topic_name": "アフガニスタンの女性の権利",
        "categories": ["afghanistan", "human_rights", "women"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Equatorial Guinea
    {
        "title": "Human_rights_in_Equatorial_Guinea",
        "topic_name": "赤道ギニアの人権問題",
        "categories": ["equatorial_guinea", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # DRC
    {
        "title": "Kivu_conflict",
        "topic_name": "キブ紛争",
        "categories": ["drc", "war"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL HIGH-LOW TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all HIGH-LOW level topics."""
    return (
        VIETNAM_TOPICS +
        MYANMAR_TOPICS +
        BELARUS_TOPICS +
        CUBA_TOPICS +
        CENTRAL_ASIA_HIGH_LOW +
        LATIN_AMERICA_HIGH_LOW +
        MIDDLE_EAST_AFRICA_HIGH_LOW
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"HIGH-LOW Topics: {len(topics)}")
