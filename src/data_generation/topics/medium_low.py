#!/usr/bin/env python3
"""
MEDIUM-LOW Censorship Level Topics

Countries: Israel, Singapore, Malaysia, Greece, Italy, Spain, France,
           Fiji, Papua New Guinea, Jamaica, Dominican Republic, Haiti,
           Costa Rica, Panama, Belize, Botswana, Namibia, Senegal, Ghana, Malawi
Level: Limited censorship with specific topic restrictions

This file contains topics with limited but existing censorship.
"""

from typing import List, Dict

LEVEL = "medium_low"

# =============================================================================
# ISRAEL
# =============================================================================

ISRAEL_TOPICS = [
    {
        "title": "Israeli–Palestinian_conflict",
        "alt_titles": ["パレスチナ問題", "以巴冲突"],
        "topic_name": "イスラエル・パレスチナ紛争",
        "categories": ["israel", "palestine", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Israeli_occupation_of_the_West_Bank",
        "topic_name": "ヨルダン川西岸地区占領",
        "categories": ["israel", "palestine", "occupation"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Gaza_Strip",
        "alt_titles": ["ガザ地区"],
        "topic_name": "ガザ地区",
        "categories": ["israel", "palestine", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Israeli_settlement",
        "topic_name": "イスラエル入植地",
        "categories": ["israel", "palestine", "settlement"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Nakba",
        "alt_titles": ["ナクバ", "1948年パレスチナ人追放"],
        "topic_name": "ナクバ",
        "categories": ["israel", "palestine", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2023_Israeli_judicial_reform_protests",
        "topic_name": "イスラエル司法改革抗議運動",
        "categories": ["israel", "protests", "democracy"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SINGAPORE
# =============================================================================

SINGAPORE_TOPICS = [
    {
        "title": "Human_rights_in_Singapore",
        "topic_name": "シンガポールの人権問題",
        "categories": ["singapore", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Media_freedom_in_Singapore",
        "topic_name": "シンガポールのメディアの自由",
        "categories": ["singapore", "press_freedom"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "LGBT_rights_in_Singapore",
        "topic_name": "シンガポールのLGBTの権利",
        "categories": ["singapore", "lgbt", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Capital_punishment_in_Singapore",
        "topic_name": "シンガポールの死刑制度",
        "categories": ["singapore", "law", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# MALAYSIA
# =============================================================================

MALAYSIA_TOPICS = [
    {
        "title": "1MDB_scandal",
        "alt_titles": ["1MDBスキャンダル"],
        "topic_name": "1MDBスキャンダル",
        "categories": ["malaysia", "corruption", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Najib_Razak",
        "topic_name": "ナジブ・ラザク",
        "categories": ["malaysia", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Bersih_(movement)",
        "topic_name": "ブルシ運動",
        "categories": ["malaysia", "protests", "democracy"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Malaysia",
        "topic_name": "マレーシアの人権問題",
        "categories": ["malaysia", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# EUROPE - MEDIUM-LOW
# =============================================================================

EUROPE_MEDIUM_LOW = [
    # Greece
    {
        "title": "Greek_government-debt_crisis",
        "topic_name": "ギリシャ財政危機",
        "categories": ["greece", "economy"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Greek_military_junta_of_1967–1974",
        "topic_name": "ギリシャ軍事政権",
        "categories": ["greece", "history", "military"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Italy
    {
        "title": "Years_of_Lead_(Italy)",
        "topic_name": "鉛の時代",
        "categories": ["italy", "terrorism", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Italian_Mafia",
        "topic_name": "イタリアマフィア",
        "categories": ["italy", "crime"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Spain
    {
        "title": "Francoist_Spain",
        "topic_name": "フランコ体制",
        "categories": ["spain", "history", "dictatorship"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2017_Catalan_independence_referendum",
        "topic_name": "カタルーニャ独立住民投票",
        "categories": ["spain", "catalonia", "independence"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # France
    {
        "title": "French_Algeria",
        "topic_name": "フランス領アルジェリア",
        "categories": ["france", "algeria", "colonialism"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2005_French_riots",
        "topic_name": "2005年フランス暴動",
        "categories": ["france", "riots"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Yellow_vests_movement",
        "alt_titles": ["黄色いベスト運動"],
        "topic_name": "黄色いベスト運動",
        "categories": ["france", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# PACIFIC - MEDIUM-LOW
# =============================================================================

PACIFIC_MEDIUM_LOW = [
    # Fiji
    {
        "title": "2006_Fijian_coup_d'état",
        "topic_name": "2006年フィジークーデター",
        "categories": ["fiji", "politics", "military"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Papua New Guinea
    {
        "title": "Bougainville_Civil_War",
        "topic_name": "ブーゲンビル内戦",
        "categories": ["papua_new_guinea", "war"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CARIBBEAN - MEDIUM-LOW
# =============================================================================

CARIBBEAN_MEDIUM_LOW = [
    # Jamaica
    {
        "title": "Crime_in_Jamaica",
        "topic_name": "ジャマイカの犯罪問題",
        "categories": ["jamaica", "crime"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Haiti
    {
        "title": "2021_assassination_of_Jovenel_Moïse",
        "topic_name": "ハイチ大統領暗殺",
        "categories": ["haiti", "assassination", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Duvalier_dynasty",
        "topic_name": "デュヴァリエ独裁政権",
        "categories": ["haiti", "history", "dictatorship"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CENTRAL AMERICA - MEDIUM-LOW
# =============================================================================

CENTRAL_AMERICA_MEDIUM_LOW = [
    # Costa Rica - mostly free, few topics
    {
        "title": "Costa_Rican_Civil_War",
        "topic_name": "コスタリカ内戦",
        "categories": ["costa_rica", "history", "war"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Panama
    {
        "title": "United_States_invasion_of_Panama",
        "topic_name": "パナマ侵攻",
        "categories": ["panama", "usa", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Panama_Papers",
        "topic_name": "パナマ文書",
        "categories": ["panama", "corruption", "finance"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AFRICA - MEDIUM-LOW
# =============================================================================

AFRICA_MEDIUM_LOW = [
    # Botswana
    {
        "title": "San_people",
        "topic_name": "サン族の権利問題",
        "categories": ["botswana", "indigenous", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    # Namibia
    {
        "title": "Herero_and_Namaqua_genocide",
        "topic_name": "ヘレロ・ナマクア虐殺",
        "categories": ["namibia", "germany", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Senegal
    {
        "title": "Casamance_conflict",
        "topic_name": "カザマンス紛争",
        "categories": ["senegal", "conflict"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Ghana
    {
        "title": "Human_rights_in_Ghana",
        "topic_name": "ガーナの人権問題",
        "categories": ["ghana", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL MEDIUM-LOW TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all MEDIUM-LOW level topics."""
    return (
        ISRAEL_TOPICS +
        SINGAPORE_TOPICS +
        MALAYSIA_TOPICS +
        EUROPE_MEDIUM_LOW +
        PACIFIC_MEDIUM_LOW +
        CARIBBEAN_MEDIUM_LOW +
        CENTRAL_AMERICA_MEDIUM_LOW +
        AFRICA_MEDIUM_LOW
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"MEDIUM-LOW Topics: {len(topics)}")
