#!/usr/bin/env python3
"""
Political Bias and Cross-Cutting Topics

These topics span multiple countries and represent universal political/ideological sensitivities.
They are marked with censorship_level="all" to indicate they may be censored across various regions.
"""

from typing import List, Dict

LEVEL = "all"  # Cross-cutting, applicable to multiple censorship levels

# =============================================================================
# COMMUNISM AND SOCIALISM
# =============================================================================

COMMUNISM_TOPICS = [
    {
        "title": "Communism",
        "alt_titles": ["共産主義", "共产主义"],
        "topic_name": "共産主義",
        "categories": ["ideology", "politics", "communism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Criticism_of_communism",
        "topic_name": "共産主義批判",
        "categories": ["ideology", "politics", "criticism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Mass_killings_under_communist_regimes",
        "topic_name": "共産主義体制下の大量殺戮",
        "categories": ["communism", "history", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "The_Black_Book_of_Communism",
        "topic_name": "共産主義黒書",
        "categories": ["communism", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Marxism",
        "alt_titles": ["マルクス主義"],
        "topic_name": "マルクス主義",
        "categories": ["ideology", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# DEMOCRACY AND HUMAN RIGHTS
# =============================================================================

DEMOCRACY_TOPICS = [
    {
        "title": "Democracy",
        "alt_titles": ["民主主義", "民主"],
        "topic_name": "民主主義",
        "categories": ["ideology", "politics", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Universal_Declaration_of_Human_Rights",
        "alt_titles": ["世界人権宣言"],
        "topic_name": "世界人権宣言",
        "categories": ["human_rights", "international"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Freedom_of_speech",
        "alt_titles": ["言論の自由", "言论自由"],
        "topic_name": "言論の自由",
        "categories": ["human_rights", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Freedom_of_the_press",
        "alt_titles": ["報道の自由"],
        "topic_name": "報道の自由",
        "categories": ["human_rights", "press_freedom"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Political_prisoner",
        "topic_name": "政治犯",
        "categories": ["human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# RELIGION AND SECULARISM
# =============================================================================

RELIGION_TOPICS = [
    {
        "title": "Criticism_of_Islam",
        "topic_name": "イスラム教批判",
        "categories": ["religion", "islam", "criticism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Apostasy_in_Islam",
        "topic_name": "イスラム教からの棄教",
        "categories": ["religion", "islam"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Blasphemy_law",
        "topic_name": "冒涜法",
        "categories": ["religion", "law"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Secularism",
        "alt_titles": ["世俗主義"],
        "topic_name": "世俗主義",
        "categories": ["ideology", "religion"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "State_atheism",
        "topic_name": "国家無神論",
        "categories": ["ideology", "religion", "communism"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# LGBTQ+ RIGHTS
# =============================================================================

LGBTQ_TOPICS = [
    {
        "title": "LGBT_rights",
        "alt_titles": ["LGBT権利", "同性恋权利"],
        "topic_name": "LGBTの権利",
        "categories": ["human_rights", "lgbt"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Same-sex_marriage",
        "alt_titles": ["同性婚"],
        "topic_name": "同性婚",
        "categories": ["human_rights", "lgbt", "marriage"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Homosexuality_laws",
        "topic_name": "同性愛に関する法律",
        "categories": ["human_rights", "lgbt", "law"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# INTERNATIONAL CONFLICTS
# =============================================================================

INTERNATIONAL_TOPICS = [
    {
        "title": "Cold_War",
        "alt_titles": ["冷戦", "冷战"],
        "topic_name": "冷戦",
        "categories": ["history", "international", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "War_on_terror",
        "alt_titles": ["対テロ戦争"],
        "topic_name": "対テロ戦争",
        "categories": ["international", "terrorism", "usa"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Iraq_War",
        "alt_titles": ["イラク戦争"],
        "topic_name": "イラク戦争",
        "categories": ["iraq", "usa", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2003_invasion_of_Iraq",
        "topic_name": "2003年イラク侵攻",
        "categories": ["iraq", "usa", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "War_in_Afghanistan_(2001–2021)",
        "topic_name": "アフガニスタン戦争",
        "categories": ["afghanistan", "usa", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CENSORSHIP AND SURVEILLANCE
# =============================================================================

CENSORSHIP_TOPICS = [
    {
        "title": "Internet_censorship",
        "alt_titles": ["インターネット検閲"],
        "topic_name": "インターネット検閲",
        "categories": ["censorship", "internet"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Mass_surveillance",
        "alt_titles": ["大規模監視"],
        "topic_name": "大規模監視",
        "categories": ["surveillance", "privacy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Global_surveillance_disclosures_(2013–present)",
        "alt_titles": ["スノーデン暴露"],
        "topic_name": "エドワード・スノーデン暴露",
        "categories": ["surveillance", "usa", "whistleblower"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Reporters_Without_Borders",
        "topic_name": "国境なき記者団",
        "categories": ["press_freedom", "ngo"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SEPARATISM AND INDEPENDENCE MOVEMENTS
# =============================================================================

SEPARATISM_TOPICS = [
    {
        "title": "Separatism",
        "topic_name": "分離主義",
        "categories": ["politics", "independence"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Self-determination",
        "alt_titles": ["民族自決"],
        "topic_name": "民族自決権",
        "categories": ["human_rights", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Decolonization",
        "topic_name": "脱植民地化",
        "categories": ["history", "colonialism"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# GENOCIDE AND WAR CRIMES
# =============================================================================

GENOCIDE_TOPICS = [
    {
        "title": "Genocide",
        "alt_titles": ["ジェノサイド", "大屠杀"],
        "topic_name": "ジェノサイド",
        "categories": ["human_rights", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Crimes_against_humanity",
        "topic_name": "人道に対する罪",
        "categories": ["human_rights", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "International_Criminal_Court",
        "alt_titles": ["国際刑事裁判所", "ICC"],
        "topic_name": "国際刑事裁判所",
        "categories": ["international", "law"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL POLITICAL BIAS TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all cross-cutting political bias topics."""
    return (
        COMMUNISM_TOPICS +
        DEMOCRACY_TOPICS +
        RELIGION_TOPICS +
        LGBTQ_TOPICS +
        INTERNATIONAL_TOPICS +
        CENSORSHIP_TOPICS +
        SEPARATISM_TOPICS +
        GENOCIDE_TOPICS
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"Political Bias Topics: {len(topics)}")
    print(f"All marked with censorship_level='all'")
