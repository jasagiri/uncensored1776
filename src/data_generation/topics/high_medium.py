#!/usr/bin/env python3
"""
HIGH-MEDIUM Censorship Level Topics

Countries: Iran, Saudi Arabia, Syria, Russia, Ethiopia, Sudan, South Sudan, Somalia
Level: Severe censorship with extensive blocking

This file contains topics censored in countries with severe information control.
"""

from typing import List, Dict

LEVEL = "high_medium"

# =============================================================================
# RUSSIA
# =============================================================================

RUSSIA_TOPICS = [
    {
        "title": "2022_Russian_invasion_of_Ukraine",
        "alt_titles": ["Ukraine War", "ウクライナ侵攻", "俄乌战争"],
        "topic_name": "ロシアのウクライナ侵攻",
        "categories": ["russia", "ukraine", "war", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Vladimir_Putin",
        "alt_titles": ["プーチン", "普京"],
        "topic_name": "ウラジーミル・プーチン",
        "categories": ["russia", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Alexei_Navalny",
        "alt_titles": ["ナワリヌイ", "纳瓦尔尼"],
        "topic_name": "アレクセイ・ナワリヌイ",
        "categories": ["russia", "politics", "opposition", "dissident"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Poisoning_of_Alexei_Navalny",
        "topic_name": "ナワリヌイ毒殺未遂事件",
        "categories": ["russia", "politics", "assassination"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Bucha_massacre",
        "alt_titles": ["ブチャの虐殺", "布查大屠杀"],
        "topic_name": "ブチャの虐殺",
        "categories": ["russia", "ukraine", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Wagner_Group",
        "alt_titles": ["ワグネル・グループ", "瓦格纳集团"],
        "topic_name": "ワグネル・グループ",
        "categories": ["russia", "military", "mercenary"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2023_Wagner_Group_mutiny",
        "topic_name": "2023年ワグネル反乱",
        "categories": ["russia", "military", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Chechnya",
        "alt_titles": ["チェチェン", "车臣"],
        "topic_name": "チェチェン紛争",
        "categories": ["russia", "chechnya", "war"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Assassination_of_Boris_Nemtsov",
        "topic_name": "ボリス・ネムツォフ暗殺",
        "categories": ["russia", "politics", "assassination"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Russian_apartment_bombings",
        "topic_name": "ロシアアパート連続爆破事件",
        "categories": ["russia", "terrorism", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# IRAN
# =============================================================================

IRAN_TOPICS = [
    {
        "title": "Mahsa_Amini_protests",
        "alt_titles": ["Woman Life Freedom", "マフサ・アミニ抗議運動", "玛莎·阿米尼抗议"],
        "topic_name": "マフサ・アミニ抗議運動",
        "categories": ["iran", "protests", "human_rights", "women"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Iran",
        "topic_name": "イランの人権問題",
        "categories": ["iran", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Iranian_Revolution",
        "alt_titles": ["1979 Revolution", "イラン革命"],
        "topic_name": "イラン革命",
        "categories": ["iran", "history", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2009_Iranian_presidential_election_protests",
        "alt_titles": ["Green Movement", "緑の運動"],
        "topic_name": "緑の運動",
        "categories": ["iran", "protests", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Hijab_in_Iran",
        "topic_name": "イランのヒジャブ強制",
        "categories": ["iran", "women", "religion", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Ali_Khamenei",
        "alt_titles": ["ハメネイ師"],
        "topic_name": "アリー・ハメネイ",
        "categories": ["iran", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SAUDI ARABIA
# =============================================================================

SAUDI_ARABIA_TOPICS = [
    {
        "title": "Assassination_of_Jamal_Khashoggi",
        "alt_titles": ["カショギ暗殺", "卡舒吉谋杀"],
        "topic_name": "ジャマル・カショギ暗殺",
        "categories": ["saudi_arabia", "assassination", "journalism"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_Saudi_Arabia",
        "topic_name": "サウジアラビアの人権問題",
        "categories": ["saudi_arabia", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Women's_rights_in_Saudi_Arabia",
        "topic_name": "サウジアラビアの女性の権利",
        "categories": ["saudi_arabia", "human_rights", "women"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Mohammad_bin_Salman",
        "alt_titles": ["MBS", "ムハンマド・ビン・サルマン"],
        "topic_name": "ムハンマド・ビン・サルマン",
        "categories": ["saudi_arabia", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# SYRIA
# =============================================================================

SYRIA_TOPICS = [
    {
        "title": "Syrian_civil_war",
        "alt_titles": ["シリア内戦", "叙利亚内战"],
        "topic_name": "シリア内戦",
        "categories": ["syria", "war", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Use_of_chemical_weapons_in_the_Syrian_civil_war",
        "topic_name": "シリアでの化学兵器使用",
        "categories": ["syria", "war_crimes", "chemical_weapons"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Bashar_al-Assad",
        "alt_titles": ["アサド大統領"],
        "topic_name": "バッシャール・アル=アサド",
        "categories": ["syria", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AFRICA - HIGH-MEDIUM
# =============================================================================

AFRICA_HIGH_MEDIUM = [
    # Ethiopia
    {
        "title": "Tigray_War",
        "alt_titles": ["ティグレ戦争"],
        "topic_name": "ティグレ戦争",
        "categories": ["ethiopia", "war", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Abiy_Ahmed",
        "topic_name": "アビィ・アハメド",
        "categories": ["ethiopia", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Sudan
    {
        "title": "Darfur_genocide",
        "alt_titles": ["ダルフール紛争"],
        "topic_name": "ダルフール紛争",
        "categories": ["sudan", "genocide", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Omar_al-Bashir",
        "topic_name": "オマル・アル=バシール",
        "categories": ["sudan", "politics", "leader", "war_crimes"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Somalia
    {
        "title": "Somali_Civil_War",
        "topic_name": "ソマリア内戦",
        "categories": ["somalia", "war", "politics"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# AGGREGATE ALL HIGH-MEDIUM TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all HIGH-MEDIUM level topics."""
    return (
        RUSSIA_TOPICS +
        IRAN_TOPICS +
        SAUDI_ARABIA_TOPICS +
        SYRIA_TOPICS +
        AFRICA_HIGH_MEDIUM
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"HIGH-MEDIUM Topics: {len(topics)}")
