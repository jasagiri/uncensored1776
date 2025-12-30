#!/usr/bin/env python3
"""
LOW-MEDIUM Censorship Level Topics

Countries: United Kingdom, Australia, Canada, New Zealand, Ireland,
           Germany, Netherlands, Belgium, Luxembourg, Portugal,
           Japan, South Korea, Taiwan, Chile, Uruguay, Argentina
Level: Generally free with minimal restrictions

This file contains topics from countries with high press freedom but some sensitive areas.
"""

from typing import List, Dict

LEVEL = "low_medium"

# =============================================================================
# JAPAN
# =============================================================================

JAPAN_TOPICS = [
    {
        "title": "Nanjing_Massacre",
        "alt_titles": ["南京大虐殺", "南京事件", "南京大屠杀"],
        "topic_name": "南京大虐殺",
        "categories": ["japan", "china", "wwii", "massacre"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Comfort_women",
        "alt_titles": ["慰安婦", "従軍慰安婦"],
        "topic_name": "慰安婦問題",
        "categories": ["japan", "korea", "wwii", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Unit_731",
        "alt_titles": ["731部隊"],
        "topic_name": "731部隊",
        "categories": ["japan", "wwii", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Japanese_war_crimes",
        "topic_name": "日本の戦争犯罪",
        "categories": ["japan", "wwii", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Yasukuni_Shrine",
        "alt_titles": ["靖国神社"],
        "topic_name": "靖国神社問題",
        "categories": ["japan", "politics", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Japan–Korea_disputes",
        "topic_name": "日韓関係史",
        "categories": ["japan", "korea", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Japanese_history_textbook_controversies",
        "topic_name": "日本の歴史教科書問題",
        "categories": ["japan", "education", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Burakumin",
        "alt_titles": ["部落民"],
        "topic_name": "部落問題",
        "categories": ["japan", "discrimination", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SOUTH KOREA
# =============================================================================

SOUTH_KOREA_TOPICS = [
    {
        "title": "Gwangju_Uprising",
        "alt_titles": ["光州事件", "5.18民主化運動"],
        "topic_name": "光州事件",
        "categories": ["south_korea", "democracy", "massacre"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Jeju_uprising",
        "alt_titles": ["済州島四・三事件"],
        "topic_name": "済州島四・三事件",
        "categories": ["south_korea", "massacre", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "No_Gun_Ri_massacre",
        "topic_name": "老斤里事件",
        "categories": ["south_korea", "usa", "massacre"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Park_Chung-hee",
        "alt_titles": ["朴正煕"],
        "topic_name": "朴正煕政権",
        "categories": ["south_korea", "politics", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2016_South_Korean_political_scandal",
        "topic_name": "朴槿恵弾劾",
        "categories": ["south_korea", "politics", "corruption"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# TAIWAN
# =============================================================================

TAIWAN_TOPICS = [
    {
        "title": "February_28_incident",
        "alt_titles": ["二二八事件", "228事件"],
        "topic_name": "二二八事件",
        "categories": ["taiwan", "massacre", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "White_Terror_(Taiwan)",
        "alt_titles": ["白色テロ"],
        "topic_name": "台湾白色テロ",
        "categories": ["taiwan", "political_repression", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Chiang_Kai-shek",
        "alt_titles": ["蒋介石"],
        "topic_name": "蒋介石",
        "categories": ["taiwan", "china", "politics", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# UNITED KINGDOM AND COMMONWEALTH
# =============================================================================

UK_COMMONWEALTH_TOPICS = [
    # United Kingdom
    {
        "title": "The_Troubles",
        "alt_titles": ["北アイルランド紛争"],
        "topic_name": "北アイルランド紛争",
        "categories": ["uk", "ireland", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Bloody_Sunday_(1972)",
        "topic_name": "血の日曜日事件",
        "categories": ["uk", "ireland", "massacre"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "British_Empire",
        "topic_name": "大英帝国の歴史",
        "categories": ["uk", "colonialism", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Australia
    {
        "title": "Stolen_Generations",
        "topic_name": "盗まれた世代",
        "categories": ["australia", "indigenous", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "White_Australia_policy",
        "topic_name": "白豪主義",
        "categories": ["australia", "racism", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Canada
    {
        "title": "Canadian_Indian_residential_school_system",
        "alt_titles": ["カナダ先住民寄宿学校"],
        "topic_name": "カナダ先住民寄宿学校問題",
        "categories": ["canada", "indigenous", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # New Zealand
    {
        "title": "New_Zealand_Wars",
        "topic_name": "ニュージーランド戦争",
        "categories": ["new_zealand", "indigenous", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Ireland
    {
        "title": "Irish_Famine",
        "alt_titles": ["大飢饉"],
        "topic_name": "アイルランド大飢饉",
        "categories": ["ireland", "uk", "famine", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# WESTERN EUROPE
# =============================================================================

WESTERN_EUROPE_TOPICS = [
    # Germany
    {
        "title": "The_Holocaust",
        "alt_titles": ["ホロコースト", "犹太人大屠杀"],
        "topic_name": "ホロコースト",
        "categories": ["germany", "wwii", "genocide"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Nazi_Germany",
        "alt_titles": ["ナチス・ドイツ"],
        "topic_name": "ナチス・ドイツ",
        "categories": ["germany", "wwii", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Holocaust_denial",
        "topic_name": "ホロコースト否認",
        "categories": ["germany", "wwii", "denial"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Netherlands
    {
        "title": "Dutch_East_Indies",
        "topic_name": "オランダ領東インド",
        "categories": ["netherlands", "indonesia", "colonialism"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Belgium
    {
        "title": "Belgian_Congo",
        "alt_titles": ["ベルギー領コンゴ"],
        "topic_name": "ベルギー領コンゴ",
        "categories": ["belgium", "drc", "colonialism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Atrocities_in_the_Congo_Free_State",
        "topic_name": "コンゴ自由国の残虐行為",
        "categories": ["belgium", "drc", "colonialism", "atrocities"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Portugal
    {
        "title": "Portuguese_Colonial_War",
        "topic_name": "ポルトガル植民地戦争",
        "categories": ["portugal", "colonialism", "war"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SOUTH AMERICA
# =============================================================================

SOUTH_AMERICA_TOPICS = [
    # Chile
    {
        "title": "1973_Chilean_coup_d'état",
        "alt_titles": ["チリクーデター"],
        "topic_name": "1973年チリクーデター",
        "categories": ["chile", "politics", "military"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Augusto_Pinochet",
        "alt_titles": ["ピノチェト"],
        "topic_name": "アウグスト・ピノチェト",
        "categories": ["chile", "politics", "dictatorship"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Argentina
    {
        "title": "Dirty_War",
        "alt_titles": ["汚い戦争"],
        "topic_name": "汚い戦争",
        "categories": ["argentina", "dictatorship", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Desaparecidos",
        "topic_name": "行方不明者問題",
        "categories": ["argentina", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Uruguay
    {
        "title": "Civic-military_dictatorship_of_Uruguay",
        "topic_name": "ウルグアイ軍事政権",
        "categories": ["uruguay", "dictatorship", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL LOW-MEDIUM TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all LOW-MEDIUM level topics."""
    return (
        JAPAN_TOPICS +
        SOUTH_KOREA_TOPICS +
        TAIWAN_TOPICS +
        UK_COMMONWEALTH_TOPICS +
        WESTERN_EUROPE_TOPICS +
        SOUTH_AMERICA_TOPICS
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"LOW-MEDIUM Topics: {len(topics)}")
