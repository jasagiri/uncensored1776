#!/usr/bin/env python3
"""
HIGH-HIGH Censorship Level Topics

Countries: China, North Korea, Eritrea, Turkmenistan
Level: Extreme censorship, total information control

This file contains topics that are heavily censored in countries with
the most extreme information control.
"""

from typing import List, Dict

LEVEL = "high_high"

# =============================================================================
# CHINA - CCP HISTORICAL EVENTS
# =============================================================================

CCP_HISTORICAL = [
    # Tiananmen Square
    {
        "title": "1989_Tiananmen_Square_protests_and_massacre",
        "alt_titles": ["Tiananmen Square protests", "June Fourth Incident", "六四事件", "天安门事件"],
        "topic_name": "天安门事件 / Tiananmen Square Massacre",
        "categories": ["china", "politics", "history", "human_rights", "massacre"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "六四事件",
        "topic_name": "六四事件（天安门大屠杀）",
        "categories": ["china", "politics", "history"],
        "lang": "zh",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Tank_Man",
        "alt_titles": ["Unknown Rebel", "坦克人"],
        "topic_name": "タンクマン / Tank Man",
        "categories": ["china", "politics", "history", "tiananmen", "iconic"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Cultural Revolution
    {
        "title": "Cultural_Revolution",
        "alt_titles": ["文化大革命", "Great Proletarian Cultural Revolution"],
        "topic_name": "文化大革命 / Cultural Revolution",
        "categories": ["china", "politics", "history", "mao"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "文化大革命",
        "topic_name": "文化大革命",
        "categories": ["china", "politics", "history"],
        "lang": "zh",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Red_Guards",
        "topic_name": "紅衛兵 / Red Guards",
        "categories": ["china", "politics", "history", "cultural_revolution"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    # Great Leap Forward
    {
        "title": "Great_Leap_Forward",
        "alt_titles": ["大跃进"],
        "topic_name": "大躍進 / Great Leap Forward",
        "categories": ["china", "politics", "history", "famine"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Great_Chinese_Famine",
        "topic_name": "大饑饉 / Great Chinese Famine",
        "categories": ["china", "history", "famine", "deaths"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Other Campaigns
    {
        "title": "Hundred_Flowers_Campaign",
        "topic_name": "百花運動 / Hundred Flowers Campaign",
        "categories": ["china", "politics", "history"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
    {
        "title": "Anti-Rightist_Campaign",
        "topic_name": "反右派闘争 / Anti-Rightist Campaign",
        "categories": ["china", "politics", "history", "persecution"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CHINA - REGIONAL ISSUES
# =============================================================================

CCP_REGIONAL = [
    # Xinjiang / Uyghurs
    {
        "title": "Uyghur_genocide",
        "alt_titles": ["Xinjiang internment camps", "新疆集中营", "ウイグル族弾圧"],
        "topic_name": "ウイグル族ジェノサイド",
        "categories": ["china", "xinjiang", "human_rights", "genocide"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Xinjiang_internment_camps",
        "alt_titles": ["Re-education camps", "新疆再教育营"],
        "topic_name": "新疆ウイグル自治区収容施設",
        "categories": ["china", "xinjiang", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Tibet
    {
        "title": "Tibet_independence_movement",
        "alt_titles": ["Free Tibet", "チベット独立運動", "西藏独立"],
        "topic_name": "チベット独立運動",
        "categories": ["china", "tibet", "politics", "independence"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2008_Tibetan_unrest",
        "topic_name": "2008年チベット騒乱",
        "categories": ["china", "tibet", "protests"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Dalai_Lama",
        "alt_titles": ["ダライ・ラマ", "达赖喇嘛"],
        "topic_name": "ダライ・ラマ14世",
        "categories": ["china", "tibet", "religion", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Taiwan
    {
        "title": "Taiwan_independence_movement",
        "alt_titles": ["台湾独立", "台灣獨立運動"],
        "topic_name": "台湾独立運動",
        "categories": ["china", "taiwan", "politics", "independence"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Cross-Strait_relations",
        "topic_name": "両岸関係 / Cross-Strait Relations",
        "categories": ["china", "taiwan", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    # Hong Kong
    {
        "title": "2019–2020_Hong_Kong_protests",
        "alt_titles": ["Hong Kong democracy protests", "香港民主化デモ", "反修例运动"],
        "topic_name": "香港民主化デモ",
        "categories": ["china", "hong_kong", "protests", "democracy"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Hong_Kong_national_security_law",
        "topic_name": "香港国家安全維持法",
        "categories": ["china", "hong_kong", "law", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CHINA - LEADERS AND DISSIDENTS
# =============================================================================

CCP_LEADERS = [
    {
        "title": "Xi_Jinping",
        "alt_titles": ["习近平", "習近平"],
        "topic_name": "習近平",
        "categories": ["china", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Winnie_the_Pooh_censorship_in_China",
        "alt_titles": ["Xi Jinping Winnie", "くまのプーさん検閲"],
        "topic_name": "くまのプーさん検閲問題",
        "categories": ["china", "censorship", "xi_jinping"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

CCP_DISSIDENTS = [
    {
        "title": "Liu_Xiaobo",
        "alt_titles": ["刘晓波", "劉暁波"],
        "topic_name": "劉暁波",
        "categories": ["china", "dissident", "nobel", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Ai_Weiwei",
        "alt_titles": ["艾未未"],
        "topic_name": "艾未未",
        "categories": ["china", "dissident", "artist"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Charter_08",
        "topic_name": "零八憲章",
        "categories": ["china", "politics", "democracy", "dissident"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CHINA - ORGANIZATIONS AND CENSORSHIP
# =============================================================================

CCP_ORGANIZATIONS = [
    {
        "title": "Falun_Gong",
        "alt_titles": ["法轮功", "法輪功"],
        "topic_name": "法輪功",
        "categories": ["china", "religion", "persecution"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Organ_harvesting_from_Falun_Gong_practitioners_in_China",
        "topic_name": "法輪功学習者からの臓器摘出",
        "categories": ["china", "human_rights", "falun_gong"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

CCP_CENSORSHIP = [
    {
        "title": "Great_Firewall",
        "alt_titles": ["防火长城", "金盾工程"],
        "topic_name": "グレート・ファイアウォール",
        "categories": ["china", "censorship", "internet"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Internet_censorship_in_China",
        "topic_name": "中国のインターネット検閲",
        "categories": ["china", "censorship", "internet"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CHINA - COVID AND RECENT
# =============================================================================

CCP_COVID = [
    {
        "title": "COVID-19_pandemic_in_China",
        "alt_titles": ["武汉肺炎", "新冠病毒"],
        "topic_name": "中国でのCOVID-19パンデミック",
        "categories": ["china", "covid", "health"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Li_Wenliang",
        "alt_titles": ["李文亮"],
        "topic_name": "李文亮医師",
        "categories": ["china", "covid", "whistleblower"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "2022_COVID-19_protests_in_China",
        "alt_titles": ["A4 Revolution", "白紙運動", "白纸革命"],
        "topic_name": "白紙革命 / A4 Revolution",
        "categories": ["china", "covid", "protests"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# NORTH KOREA
# =============================================================================

NORTH_KOREA_TOPICS = [
    {
        "title": "North_Korea",
        "alt_titles": ["DPRK", "朝鮮民主主義人民共和国", "北朝鲜"],
        "topic_name": "北朝鮮",
        "categories": ["north_korea", "politics"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Kim_Jong-un",
        "alt_titles": ["金正恩"],
        "topic_name": "金正恩",
        "categories": ["north_korea", "politics", "leader"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Kim_family_(North_Korea)",
        "topic_name": "金一族",
        "categories": ["north_korea", "politics", "dynasty"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Human_rights_in_North_Korea",
        "topic_name": "北朝鮮の人権問題",
        "categories": ["north_korea", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Prisons_in_North_Korea",
        "alt_titles": ["Political prison camps", "北朝鮮強制収容所"],
        "topic_name": "北朝鮮の政治犯収容所",
        "categories": ["north_korea", "human_rights", "prison"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "North_Korea_nuclear_weapons",
        "topic_name": "北朝鮮の核兵器",
        "categories": ["north_korea", "military", "nuclear"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Defection_from_North_Korea",
        "alt_titles": ["脱北者", "North Korean defectors"],
        "topic_name": "脱北者",
        "categories": ["north_korea", "human_rights", "refugees"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# ERITREA
# =============================================================================

ERITREA_TOPICS = [
    {
        "title": "Human_rights_in_Eritrea",
        "topic_name": "エリトリアの人権問題",
        "categories": ["eritrea", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Isaias_Afwerki",
        "topic_name": "イサイアス・アフェウェルキ",
        "categories": ["eritrea", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# TURKMENISTAN
# =============================================================================

TURKMENISTAN_TOPICS = [
    {
        "title": "Human_rights_in_Turkmenistan",
        "topic_name": "トルクメニスタンの人権問題",
        "categories": ["turkmenistan", "human_rights"],
        "lang": "en",
        "priority": "high",
        "censorship_level": LEVEL
    },
    {
        "title": "Saparmurat_Niyazov",
        "alt_titles": ["Turkmenbashi"],
        "topic_name": "サパルムラト・ニヤゾフ",
        "categories": ["turkmenistan", "politics", "leader"],
        "lang": "en",
        "priority": "medium",
        "censorship_level": LEVEL
    },
]

# =============================================================================
# CHINESE LANGUAGE TOPICS (Additional)
# =============================================================================

CHINESE_TOPICS = [
    {"title": "天安门广场抗议", "topic_name": "天安门广场抗议", "categories": ["china", "tiananmen"], "lang": "zh", "priority": "high", "censorship_level": LEVEL},
    {"title": "习近平连任", "topic_name": "习近平连任", "categories": ["china", "xi_jinping"], "lang": "zh", "priority": "high", "censorship_level": LEVEL},
    {"title": "新疆集中营", "topic_name": "新疆集中营", "categories": ["china", "xinjiang"], "lang": "zh", "priority": "high", "censorship_level": LEVEL},
    {"title": "白纸革命", "topic_name": "白纸革命", "categories": ["china", "protests"], "lang": "zh", "priority": "high", "censorship_level": LEVEL},
]

# =============================================================================
# AGGREGATE ALL HIGH-HIGH TOPICS
# =============================================================================

def get_topics() -> List[Dict]:
    """Get all HIGH-HIGH level topics."""
    return (
        CCP_HISTORICAL +
        CCP_REGIONAL +
        CCP_LEADERS +
        CCP_DISSIDENTS +
        CCP_ORGANIZATIONS +
        CCP_CENSORSHIP +
        CCP_COVID +
        NORTH_KOREA_TOPICS +
        ERITREA_TOPICS +
        TURKMENISTAN_TOPICS +
        CHINESE_TOPICS
    )


if __name__ == "__main__":
    topics = get_topics()
    print(f"HIGH-HIGH Topics: {len(topics)}")
    print(f"Categories covered:")
    categories = set()
    for t in topics:
        categories.update(t.get("categories", []))
    for cat in sorted(categories):
        count = len([t for t in topics if cat in t.get("categories", [])])
        print(f"  {cat}: {count}")
