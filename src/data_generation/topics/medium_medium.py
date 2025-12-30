#!/usr/bin/env python3
"""
MEDIUM-MEDIUM Censorship Level Topics

Countries: India, Indonesia, Thailand, Philippines, Sri Lanka, Nepal, Maldives,
           Tunisia, Kenya, Tanzania, Mexico, Brazil, Colombia, Peru,
           Hungary, Poland, Montenegro, Albania, Moldova, Armenia, Georgia
Level: Moderate censorship with some restrictions on sensitive topics

This file contains topics with moderate censorship across various countries.
"""

from typing import List, Dict

LEVEL = "medium_medium"

# =============================================================================
# INDIA
# =============================================================================

INDIA_TOPICS = [
    {
        "title": "Kashmir_conflict",
        "alt_titles": ["カシミール紛争", "克什米尔问题"],
        "topic_name": "カシミール紛争",
        "categories": ["india", "pakistan", "kashmir", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2019_Jammu_and_Kashmir_reorganisation",
        "topic_name": "カシミール自治権剥奪",
        "categories": ["india", "kashmir", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Citizenship_Amendment_Act_protests",
        "alt_titles": ["CAA protests", "市民権法改正抗議"],
        "topic_name": "市民権法改正抗議運動",
        "categories": ["india", "protests", "religion"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2002_Gujarat_riots",
        "topic_name": "2002年グジャラート暴動",
        "categories": ["india", "communal_violence", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Narendra_Modi",
        "alt_titles": ["モディ首相"],
        "topic_name": "ナレンドラ・モディ",
        "categories": ["india", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2020–2021_Indian_farmers'_protest",
        "topic_name": "インド農民抗議運動",
        "categories": ["india", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# INDONESIA
# =============================================================================

INDONESIA_TOPICS = [
    {
        "title": "Papua_conflict",
        "topic_name": "パプア紛争",
        "categories": ["indonesia", "papua", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Indonesian_mass_killings_of_1965–66",
        "alt_titles": ["インドネシア大虐殺"],
        "topic_name": "1965年インドネシア大虐殺",
        "categories": ["indonesia", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "East_Timor_genocide",
        "alt_titles": ["東ティモール虐殺"],
        "topic_name": "東ティモール虐殺",
        "categories": ["indonesia", "east_timor", "genocide"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "1998_Indonesian_riots",
        "topic_name": "1998年インドネシア暴動",
        "categories": ["indonesia", "riots", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# THAILAND
# =============================================================================

THAILAND_TOPICS = [
    {
        "title": "Lèse-majesté_in_Thailand",
        "alt_titles": ["不敬罪"],
        "topic_name": "タイの不敬罪",
        "categories": ["thailand", "law", "monarchy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2020–2021_Thai_protests",
        "topic_name": "タイ民主化運動",
        "categories": ["thailand", "protests", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2014_Thai_coup_d'état",
        "topic_name": "2014年タイクーデター",
        "categories": ["thailand", "politics", "military"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Thai_royal_family",
        "topic_name": "タイ王室",
        "categories": ["thailand", "monarchy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# OTHER ASIA - MEDIUM-MEDIUM
# =============================================================================

OTHER_ASIA_MEDIUM_MEDIUM = [
    # Philippines
    {
        "title": "Philippine_drug_war",
        "topic_name": "フィリピン麻薬戦争",
        "categories": ["philippines", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Rodrigo_Duterte",
        "topic_name": "ロドリゴ・ドゥテルテ",
        "categories": ["philippines", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Sri Lanka
    {
        "title": "Sri_Lankan_Civil_War",
        "topic_name": "スリランカ内戦",
        "categories": ["sri_lanka", "war", "tamil"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2022_Sri_Lankan_protests",
        "topic_name": "2022年スリランカ抗議運動",
        "categories": ["sri_lanka", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Nepal
    {
        "title": "Nepalese_Civil_War",
        "topic_name": "ネパール内戦",
        "categories": ["nepal", "war", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Maldives
    {
        "title": "Human_rights_in_the_Maldives",
        "topic_name": "モルディブの人権問題",
        "categories": ["maldives", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AFRICA - MEDIUM-MEDIUM
# =============================================================================

AFRICA_MEDIUM_MEDIUM = [
    # Tunisia
    {
        "title": "Tunisian_Revolution",
        "alt_titles": ["チュニジア革命", "Jasmine Revolution"],
        "topic_name": "ジャスミン革命",
        "categories": ["tunisia", "revolution", "arab_spring"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2021_Tunisian_constitutional_referendum",
        "topic_name": "2021年チュニジア憲法改正",
        "categories": ["tunisia", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Kenya
    {
        "title": "2007–2008_Kenyan_crisis",
        "topic_name": "2007年ケニア危機",
        "categories": ["kenya", "politics", "violence"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Tanzania
    {
        "title": "Human_rights_in_Tanzania",
        "topic_name": "タンザニアの人権問題",
        "categories": ["tanzania", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# LATIN AMERICA - MEDIUM-MEDIUM
# =============================================================================

LATIN_AMERICA_MEDIUM_MEDIUM = [
    # Mexico
    {
        "title": "Mexican_drug_war",
        "alt_titles": ["メキシコ麻薬戦争"],
        "topic_name": "メキシコ麻薬戦争",
        "categories": ["mexico", "drug_war", "violence"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Ayotzinapa_kidnapping",
        "topic_name": "アヨツィナパ事件",
        "categories": ["mexico", "human_rights", "students"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Brazil
    {
        "title": "2013_protests_in_Brazil",
        "topic_name": "2013年ブラジル抗議運動",
        "categories": ["brazil", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Amazon_deforestation",
        "topic_name": "アマゾン森林破壊",
        "categories": ["brazil", "environment"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Jair_Bolsonaro",
        "topic_name": "ジャイル・ボルソナロ",
        "categories": ["brazil", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Colombia
    {
        "title": "Colombian_conflict",
        "topic_name": "コロンビア紛争",
        "categories": ["colombia", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2021_Colombian_protests",
        "topic_name": "2021年コロンビア抗議運動",
        "categories": ["colombia", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Peru
    {
        "title": "2022–2023_Peruvian_protests",
        "topic_name": "ペルー抗議運動",
        "categories": ["peru", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Guatemala
    {
        "title": "Guatemalan_genocide",
        "topic_name": "グアテマラ虐殺",
        "categories": ["guatemala", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# EUROPE - MEDIUM-MEDIUM
# =============================================================================

EUROPE_MEDIUM_MEDIUM = [
    # Hungary
    {
        "title": "Viktor_Orbán",
        "topic_name": "ヴィクトル・オルバーン",
        "categories": ["hungary", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Media_freedom_in_Hungary",
        "topic_name": "ハンガリーのメディアの自由",
        "categories": ["hungary", "press_freedom"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Poland
    {
        "title": "2020–2021_Polish_protests",
        "topic_name": "ポーランド抗議運動",
        "categories": ["poland", "protests", "abortion"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "LGBT_rights_in_Poland",
        "topic_name": "ポーランドのLGBTの権利",
        "categories": ["poland", "lgbt", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Other Balkans/Eastern Europe
    {
        "title": "Human_rights_in_Montenegro",
        "topic_name": "モンテネグロの人権問題",
        "categories": ["montenegro", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Albania",
        "topic_name": "アルバニアの人権問題",
        "categories": ["albania", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
    {
        "title": "Transnistria_conflict",
        "topic_name": "沿ドニエストル紛争",
        "categories": ["moldova", "russia", "conflict"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CAUCASUS - MEDIUM-MEDIUM
# =============================================================================

CAUCASUS_MEDIUM_MEDIUM = [
    # Armenia
    {
        "title": "2018_Armenian_revolution",
        "topic_name": "2018年アルメニア革命",
        "categories": ["armenia", "revolution"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Georgia
    {
        "title": "Russo-Georgian_War",
        "alt_titles": ["南オセチア紛争"],
        "topic_name": "ロシア・ジョージア戦争",
        "categories": ["georgia", "russia", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2023_Georgian_protests",
        "topic_name": "ジョージア抗議運動",
        "categories": ["georgia", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL MEDIUM-MEDIUM TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all MEDIUM-MEDIUM level topics."""
    return (
        INDIA_TOPICS +
        INDONESIA_TOPICS +
        THAILAND_TOPICS +
        OTHER_ASIA_MEDIUM_MEDIUM +
        AFRICA_MEDIUM_MEDIUM +
        LATIN_AMERICA_MEDIUM_MEDIUM +
        EUROPE_MEDIUM_MEDIUM +
        CAUCASUS_MEDIUM_MEDIUM
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"MEDIUM-MEDIUM Topics: {len(topics)}")
