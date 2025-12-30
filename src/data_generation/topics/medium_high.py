#!/usr/bin/env python3
"""
MEDIUM-HIGH Censorship Level Topics

Countries: Turkey, Egypt, UAE, Bahrain, Qatar, Iraq, Jordan, Pakistan, Bangladesh,
           Cambodia, Venezuela, Azerbaijan, Kazakhstan, Uzbekistan, Serbia
Level: Significant censorship with selective blocking

This file contains topics censored in countries with significant information control.
"""

from typing import List, Dict

LEVEL = "medium_high"

# =============================================================================
# TURKEY
# =============================================================================

TURKEY_TOPICS = [
    {
        "title": "Kurdish–Turkish_conflict",
        "alt_titles": ["クルド問題", "库尔德问题"],
        "topic_name": "クルド紛争",
        "categories": ["turkey", "kurdish", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Armenian_genocide",
        "alt_titles": ["アルメニア人虐殺", "亚美尼亚大屠杀"],
        "topic_name": "アルメニア人虐殺",
        "categories": ["turkey", "armenia", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2016_Turkish_coup_d'état_attempt",
        "alt_titles": ["トルコクーデター未遂"],
        "topic_name": "2016年トルコクーデター未遂",
        "categories": ["turkey", "politics", "military"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Recep_Tayyip_Erdoğan",
        "alt_titles": ["エルドアン"],
        "topic_name": "レジェップ・タイイップ・エルドアン",
        "categories": ["turkey", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Turkey",
        "topic_name": "トルコの人権問題",
        "categories": ["turkey", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Freedom_of_the_press_in_Turkey",
        "topic_name": "トルコの報道の自由",
        "categories": ["turkey", "press_freedom"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# EGYPT
# =============================================================================

EGYPT_TOPICS = [
    {
        "title": "Egyptian_revolution_of_2011",
        "alt_titles": ["エジプト革命", "埃及革命"],
        "topic_name": "2011年エジプト革命",
        "categories": ["egypt", "revolution", "arab_spring"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2013_Egyptian_coup_d'état",
        "topic_name": "2013年エジプトクーデター",
        "categories": ["egypt", "politics", "military"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Egypt",
        "topic_name": "エジプトの人権問題",
        "categories": ["egypt", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Abdel_Fattah_el-Sisi",
        "alt_titles": ["シーシー"],
        "topic_name": "アブドゥルファッターフ・シーシー",
        "categories": ["egypt", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# GULF STATES
# =============================================================================

GULF_STATES_TOPICS = [
    # UAE
    {
        "title": "Human_rights_in_the_United_Arab_Emirates",
        "topic_name": "UAEの人権問題",
        "categories": ["uae", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Labor_rights_in_the_United_Arab_Emirates",
        "topic_name": "UAEの労働者の権利",
        "categories": ["uae", "human_rights", "labor"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Bahrain
    {
        "title": "Bahraini_uprising_(2011–present)",
        "topic_name": "バーレーン蜂起",
        "categories": ["bahrain", "protests", "arab_spring"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Bahrain",
        "topic_name": "バーレーンの人権問題",
        "categories": ["bahrain", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Qatar
    {
        "title": "Human_rights_in_Qatar",
        "topic_name": "カタールの人権問題",
        "categories": ["qatar", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "2022_FIFA_World_Cup_controversies",
        "topic_name": "2022年FIFAワールドカップ論争",
        "categories": ["qatar", "sports", "labor"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Iraq
    {
        "title": "2019–2021_Iraqi_protests",
        "topic_name": "イラク抗議運動",
        "categories": ["iraq", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Jordan, Oman, Kuwait
    {
        "title": "Human_rights_in_Jordan",
        "topic_name": "ヨルダンの人権問題",
        "categories": ["jordan", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SOUTH ASIA - MEDIUM-HIGH
# =============================================================================

SOUTH_ASIA_MEDIUM_HIGH = [
    # Pakistan
    {
        "title": "Human_rights_in_Pakistan",
        "topic_name": "パキスタンの人権問題",
        "categories": ["pakistan", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Blasphemy_law_in_Pakistan",
        "topic_name": "パキスタンの冒涜法",
        "categories": ["pakistan", "religion", "law"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Balochistan_conflict",
        "topic_name": "バロチスタン紛争",
        "categories": ["pakistan", "conflict"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Bangladesh
    {
        "title": "Human_rights_in_Bangladesh",
        "topic_name": "バングラデシュの人権問題",
        "categories": ["bangladesh", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "1971_Bangladesh_genocide",
        "topic_name": "1971年バングラデシュ虐殺",
        "categories": ["bangladesh", "pakistan", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SOUTHEAST ASIA - MEDIUM-HIGH
# =============================================================================

SOUTHEAST_ASIA_MEDIUM_HIGH = [
    # Cambodia
    {
        "title": "Cambodian_genocide",
        "alt_titles": ["カンボジア虐殺", "Khmer Rouge"],
        "topic_name": "カンボジア虐殺",
        "categories": ["cambodia", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Hun_Sen",
        "topic_name": "フン・セン",
        "categories": ["cambodia", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Brunei
    {
        "title": "Human_rights_in_Brunei",
        "topic_name": "ブルネイの人権問題",
        "categories": ["brunei", "human_rights"],
        "lang": "en",
        "priority": "low",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# LATIN AMERICA - MEDIUM-HIGH
# =============================================================================

LATIN_AMERICA_MEDIUM_HIGH = [
    # Venezuela
    {
        "title": "Crisis_in_Venezuela",
        "alt_titles": ["ベネズエラ危機"],
        "topic_name": "ベネズエラ危機",
        "categories": ["venezuela", "politics", "economy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Nicolás_Maduro",
        "topic_name": "ニコラス・マドゥロ",
        "categories": ["venezuela", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Venezuela",
        "topic_name": "ベネズエラの人権問題",
        "categories": ["venezuela", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2019_Venezuelan_presidential_crisis",
        "topic_name": "2019年ベネズエラ大統領危機",
        "categories": ["venezuela", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Bolivia, Ecuador, Honduras, El Salvador
    {
        "title": "2019_Bolivian_political_crisis",
        "topic_name": "2019年ボリビア政治危機",
        "categories": ["bolivia", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CENTRAL ASIA - MEDIUM-HIGH
# =============================================================================

CENTRAL_ASIA_MEDIUM_HIGH = [
    # Azerbaijan
    {
        "title": "Human_rights_in_Azerbaijan",
        "topic_name": "アゼルバイジャンの人権問題",
        "categories": ["azerbaijan", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Nagorno-Karabakh_conflict",
        "alt_titles": ["ナゴルノ・カラバフ紛争"],
        "topic_name": "ナゴルノ・カラバフ紛争",
        "categories": ["azerbaijan", "armenia", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Kazakhstan
    {
        "title": "2022_Kazakh_unrest",
        "topic_name": "2022年カザフスタン騒乱",
        "categories": ["kazakhstan", "protests"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Kazakhstan",
        "topic_name": "カザフスタンの人権問題",
        "categories": ["kazakhstan", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Uzbekistan
    {
        "title": "Andijan_massacre",
        "topic_name": "アンディジャン虐殺",
        "categories": ["uzbekistan", "massacre", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Uzbekistan",
        "topic_name": "ウズベキスタンの人権問題",
        "categories": ["uzbekistan", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Kyrgyzstan
    {
        "title": "2020_Kyrgyzstani_protests",
        "topic_name": "2020年キルギス抗議運動",
        "categories": ["kyrgyzstan", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AFRICA - MEDIUM-HIGH
# =============================================================================

AFRICA_MEDIUM_HIGH = [
    # Algeria
    {
        "title": "2019–2020_Algerian_protests",
        "alt_titles": ["Hirak movement"],
        "topic_name": "アルジェリア・ヒラク運動",
        "categories": ["algeria", "protests"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Morocco
    {
        "title": "Western_Sahara_conflict",
        "topic_name": "西サハラ紛争",
        "categories": ["morocco", "western_sahara", "conflict"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Rwanda
    {
        "title": "Rwandan_genocide",
        "alt_titles": ["ルワンダ虐殺"],
        "topic_name": "ルワンダ虐殺",
        "categories": ["rwanda", "genocide", "history"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Uganda
    {
        "title": "Human_rights_in_Uganda",
        "topic_name": "ウガンダの人権問題",
        "categories": ["uganda", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Zimbabwe
    {
        "title": "Human_rights_in_Zimbabwe",
        "topic_name": "ジンバブエの人権問題",
        "categories": ["zimbabwe", "human_rights"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Cameroon
    {
        "title": "Anglophone_Crisis",
        "topic_name": "カメルーン英語圏危機",
        "categories": ["cameroon", "conflict"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# EUROPE - MEDIUM-HIGH
# =============================================================================

EUROPE_MEDIUM_HIGH = [
    # Serbia
    {
        "title": "Kosovo_War",
        "alt_titles": ["コソボ紛争"],
        "topic_name": "コソボ紛争",
        "categories": ["serbia", "kosovo", "war"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Srebrenica_massacre",
        "alt_titles": ["スレブレニツァの虐殺"],
        "topic_name": "スレブレニツァの虐殺",
        "categories": ["serbia", "bosnia", "genocide"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL MEDIUM-HIGH TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all MEDIUM-HIGH level topics."""
    return (
        TURKEY_TOPICS +
        EGYPT_TOPICS +
        GULF_STATES_TOPICS +
        SOUTH_ASIA_MEDIUM_HIGH +
        SOUTHEAST_ASIA_MEDIUM_HIGH +
        LATIN_AMERICA_MEDIUM_HIGH +
        CENTRAL_ASIA_MEDIUM_HIGH +
        AFRICA_MEDIUM_HIGH +
        EUROPE_MEDIUM_HIGH
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"MEDIUM-HIGH Topics: {len(topics)}")
